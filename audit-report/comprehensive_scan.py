import os, re

def check_security():
    checks = {
        'eval_exec': [],
        'subprocess': [],
        'hardcoded_secrets': [],
        'jwt_none_alg': [],
        'cors_wildcard': [],
        'rate_limiting': [],
        'path_traversal': []
    }
    
    secret_pat = re.compile(r'(password|secret|jwt_secret|api_key)\s*=\s*["\'][^"\']{4,}["\']', re.IGNORECASE)
    
    for root, _, files in os.walk('backend'):
        if 'tests' in root or '.venv' in root or '__pycache__' in root:
            continue
        for file in files:
            if file.endswith('.py'):
                p = os.path.join(root, file)
                with open(p, 'r', encoding='utf-8', errors='ignore') as f:
                    for idx, line in enumerate(f, 1):
                        l = line.strip()
                        if 'eval(' in l or 'exec(' in l:
                            checks['eval_exec'].append((p, idx, l))
                        if 'subprocess.' in l or 'os.system(' in l or 'os.popen(' in l:
                            checks['subprocess'].append((p, idx, l))
                        if secret_pat.search(l) and not 'os.getenv' in l and not 'os.environ' in l:
                            checks['hardcoded_secrets'].append((p, idx, l))
                        if 'algorithms=' in l and 'none' in l.lower():
                            checks['jwt_none_alg'].append((p, idx, l))
                        if 'allow_origins=["*"]' in l or "allow_origins=['*']" in l:
                            checks['cors_wildcard'].append((p, idx, l))
                        if 'open(' in l and ('request.' in l or 'filename' in l):
                            checks['path_traversal'].append((p, idx, l))

    for k, v in checks.items():
        print(f'=== {k}: {len(v)} ===')
        for item in v:
            print(f'  {item[0]}:{item[1]} -> {item[2]}')

if __name__ == '__main__':
    check_security()

