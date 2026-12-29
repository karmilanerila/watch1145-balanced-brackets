import sys, os, glob
OPEN = {'(': ')', '[': ']', '{': '}'}
CLOSE = {')', ']', '}'}
def verdict(line):
    stack = []
    for ch in line:
        if ch in OPEN:
            stack.append(OPEN[ch])
        elif ch in CLOSE:
            if not stack or stack.pop() != ch:
                return 'false'
    return 'true' if not stack else 'false'
def process(text):
    lines = text.split('\n')
    if lines and lines[-1] == '':
        lines.pop()
    return ''.join(verdict(l) + '\n' for l in lines)
def main():
    args = sys.argv[1:]
    if args:
        for path in args:
            with open(path, encoding='utf-8', errors='replace') as f:
                sys.stdout.write(process(f.read()))
        return
    ins = sorted(glob.glob('/input/*.in'))
    if ins:
        os.makedirs('/output', exist_ok=True)
        for path in ins:
            out = '/output/' + os.path.splitext(os.path.basename(path))[0] + '.out'
            with open(path, encoding='utf-8', errors='replace') as f:
                data = process(f.read())
            with open(out, 'w', encoding='utf-8') as f:
                f.write(data)
        return
    sys.stdout.write(process(sys.stdin.read()))
if __name__ == '__main__':
    main()
