import os
parts = []
parts.append('2 AM, fourth opening: ')
parts.append('please collect your ')
parts.append('barefoot snack goblin, ')
parts.append('he is negotiating ')
parts.append('with the pickles.')
entry = ''.join(parts)
out = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
os.makedirs(out, exist_ok=True)
open(os.path.join(out, 'entry.txt'), 'w').write(entry)
print(entry)
