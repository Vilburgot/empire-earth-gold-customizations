"""Check or restore a local New Horizons upstream-update backup; dry run by default."""
from pathlib import Path
import argparse, hashlib, json, subprocess, os

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--game-root',type=Path,required=True)
    parser.add_argument('--backup',required=True)
    parser.add_argument('--repository-root',type=Path)
    parser.add_argument('--apply',action='store_true')
    args=parser.parse_args();root=args.game_root.resolve()
    if Path(args.backup).name!=args.backup or not args.backup.startswith('backup-new-horizons-'):
        raise ValueError('Use somente o nome da pasta de backup dentro da coleção.')
    backup=(root/args.backup).resolve()
    if not backup.is_relative_to(root):raise ValueError('Backup fora da coleção.')
    rows=json.loads((backup/'plan.json').read_text());actions=[]
    sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else None
    for row in rows:
        relative=Path(row['path'])
        if relative.is_absolute() or '..' in relative.parts:raise ValueError('Caminho inválido no plano.')
        target=(root/relative).resolve();source=(backup/'files'/relative).resolve()
        if not target.is_relative_to(root) or not source.is_relative_to(backup):raise ValueError('Caminho fora da raiz.')
        if row['before_sha256'] is not None and sha(source)!=row['before_sha256']:raise ValueError('Backup corrompido: '+row['path'])
        current=sha(target)
        if current==row['before_sha256']:continue
        if current!=row['after_sha256']:raise ValueError('Edição posterior protegida: '+row['path'])
        actions.append((row,target,source))
    if args.repository_root:
        manifest=args.repository_root.resolve()/'reports/installation-manifest.json'
        current=json.loads(manifest.read_text())
        original=json.loads((backup/'installation-manifest-before.json').read_text())
        if current!=original and current.get('local_development')!='new-horizons-upstream-integration':
            raise ValueError('Manifesto do repositório corresponde a outra etapa.')
    if args.apply:
        running=subprocess.check_output(['powershell','-NoProfile','-Command',"@(Get-Process EE-AOC,'Empire Earth' -ErrorAction SilentlyContinue).Count"],text=True).strip()
        if running!='0':raise ValueError('Feche os jogos antes de restaurar.')
        for row,target,source in actions:
            if row['new_file']:target.unlink()
            else:
                temp=target.with_name(target.name+'.restore-new-horizons-tmp');temp.write_bytes(source.read_bytes());os.replace(temp,target)
            assert sha(target)==row['before_sha256']
        if args.repository_root:manifest.write_bytes((backup/'installation-manifest-before.json').read_bytes())
    print(json.dumps(dict(passed=True,applied=args.apply,files_to_restore=len(actions),backup_checked=True)))

if __name__=='__main__':main()
