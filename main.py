import sys

def rle(line: str) -> str:
    if not line:
        return ""
    out = []
    prev = line[0]
    cnt = 1
    append = out.append
    for ch in line[1:]:
        if ch == prev:
            cnt += 1
        else:
            append(prev)
            append(str(cnt))
            prev = ch
            cnt = 1
    append(prev)
    append(str(cnt))
    return "".join(out)

def main() -> None:
    import os
    ids = [f[:-3] for f in os.listdir('/input') if f.endswith('.in')]
    for sid in ids:
        with open(f'/input/{sid}.in', 'rb') as f:
            data = f.read()
        text = data.decode('ascii').rstrip('\r\n')
        enc = rle(text)
        with open(f'/output/{sid}.out', 'w', encoding='ascii') as o:
            o.write(enc + '\n')

if __name__ == '__main__':
    main()
