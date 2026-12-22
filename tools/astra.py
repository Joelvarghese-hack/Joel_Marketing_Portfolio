#!/usr/bin/env python3
"""Ask GPT 6.3 Astra through APIPod's OpenAI-compatible Chat Completions API.

  python3 tools/astra.py "Your question"
  echo "Your question" | python3 tools/astra.py
  python3 tools/astra.py --effort high --system "You are a sharp copy editor." "Tighten this line: ..."
  python3 tools/astra.py --smoke        # one tiny request that checks the key, the network and the model

The key is read from APIPOD_API_KEY and is never written anywhere. In Joel's Claude cloud
environment the proxy adds the real key to requests for api.apipod.ai, so a placeholder is enough:
  APIPOD_API_KEY=sk-proxy-injected-placeholder python3 tools/astra.py --smoke

Optional settings: APIPOD_BASE_URL (default https://api.apipod.ai/v1) and APIPOD_MODEL
(default gpt-6.3-astra). Replies stream by default, because APIPod stops non-streaming
requests on api.apipod.ai after 120 seconds and high reasoning effort can take longer.
No third-party packages are needed.
"""
import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request

BASE_URL = os.environ.get('APIPOD_BASE_URL', 'https://api.apipod.ai/v1').rstrip('/')
MODEL = os.environ.get('APIPOD_MODEL', 'gpt-6.3-astra')
# Values APIPod documents for gpt-6.3-astra. 'none' is rejected with HTTP 400.
EFFORTS = ['low', 'medium', 'high', 'xhigh', 'max']


def _open(body, timeout):
    key = os.environ.get('APIPOD_API_KEY', '').strip()
    if not key:
        sys.exit('APIPOD_API_KEY is not set. Export your APIPod key first (see tools/README.md).')
    req = urllib.request.Request(
        BASE_URL + '/chat/completions', data=json.dumps(body).encode('utf-8'), method='POST',
        headers={'Authorization': 'Bearer ' + key, 'Content-Type': 'application/json',
                 'Accept': 'text/event-stream' if body.get('stream') else 'application/json'})
    try:
        return urllib.request.urlopen(req, timeout=timeout)
    except urllib.error.HTTPError as e:
        detail = e.read().decode('utf-8', 'replace')
        try:
            detail = json.loads(detail)['error']['message']
        except (ValueError, KeyError, TypeError):
            detail = detail[:400]
        sys.exit(f'APIPod returned HTTP {e.code}: {detail}')
    except urllib.error.URLError as e:
        sys.exit(f'Could not reach {BASE_URL}: {e.reason}')


def ask(messages, effort='medium', stream=True, timeout=600, out=sys.stdout):
    """Send chat messages and return (reply text, info). With `out`, text is written as it arrives."""
    if effort not in EFFORTS:
        raise ValueError(f'effort must be one of {EFFORTS}')
    body = {'model': MODEL, 'reasoning_effort': effort, 'messages': messages}
    if stream:
        body['stream'] = True
    started = time.time()
    with _open(body, timeout) as r:
        info = {'request_id': r.headers.get('X-Request-Id')}
        if not stream:
            data = json.load(r)
            choice = data['choices'][0]
            text = choice['message'].get('content') or ''
            info.update(model=data.get('model'), finish=choice.get('finish_reason'), usage=data.get('usage'))
            if out:
                out.write(text)
        else:
            parts = []
            for raw in r:
                line = raw.decode('utf-8', 'replace').strip()
                if not line.startswith('data:'):
                    continue
                payload = line[5:].strip()
                if payload == '[DONE]':
                    break
                chunk = json.loads(payload)
                info['model'] = chunk.get('model') or info.get('model')
                if chunk.get('usage'):
                    info['usage'] = chunk['usage']
                for choice in chunk.get('choices', []):
                    piece = (choice.get('delta') or {}).get('content') or ''
                    if piece:
                        parts.append(piece)
                        if out:
                            out.write(piece)
                            out.flush()
                    if choice.get('finish_reason'):
                        info['finish'] = choice['finish_reason']
            text = ''.join(parts)
    info['seconds'] = round(time.time() - started, 1)
    return text, info


def main():
    p = argparse.ArgumentParser(description='Ask GPT 6.3 Astra through APIPod.')
    p.add_argument('prompt', nargs='*', help='the question (or pipe it in on stdin)')
    p.add_argument('--system', help='optional system message')
    p.add_argument('--effort', choices=EFFORTS, default='medium', help='reasoning effort (default: medium)')
    p.add_argument('--no-stream', action='store_true', help='wait for the whole reply instead of streaming it')
    p.add_argument('--smoke', action='store_true', help='send one tiny request and check the reply')
    a = p.parse_args()

    if a.smoke:
        text, info = ask([{'role': 'user', 'content': 'Reply with exactly one word: pong'}],
                         effort='low', stream=False, out=None)
        ok = text.strip().strip('.').lower() == 'pong'
        print(json.dumps({'ok': ok, 'reply': text, **info}))
        sys.exit(0 if ok else 1)

    prompt = ' '.join(a.prompt).strip()
    if not prompt and not sys.stdin.isatty():
        prompt = sys.stdin.read().strip()
    if not prompt:
        p.error('give a prompt as an argument or on stdin')
    messages = ([{'role': 'system', 'content': a.system}] if a.system else []) + [{'role': 'user', 'content': prompt}]
    text, info = ask(messages, effort=a.effort, stream=not a.no_stream)
    sys.stdout.write('\n')
    usage = info.get('usage') or {}
    tokens = f" · {usage['total_tokens']} tokens" if 'total_tokens' in usage else ''
    print(f"[{info.get('model')} · effort {a.effort} · {info['seconds']}s{tokens}]", file=sys.stderr)


if __name__ == '__main__':
    main()
