import os

def audit_sql():
    findings = []
    for root, _, files in os.walk('backend/app'):
        for file in files:
            if file.endswith('.py'):
                p = os.path.join(root, file)
                with open(p, 'r', encoding='utf-8', errors='ignore') as f:
                    lines = f.readlines()
                    for idx, line in enumerate(lines, 1):
                        l = line.strip()
                        if 'cur.execute(' in l or 'cursor.execute(' in l:
                            if '%s' not in l and ('f"' in l or "f'" in l or '.format' in l):
                                findings.append((p, idx, l))
    return findings

if __name__ == '__main__':
    res = audit_sql()
    print(f'Total potential raw queries: {len(res)}')
    for p, idx, l in res:
        print(f'{p}:{idx} -> {l}')

