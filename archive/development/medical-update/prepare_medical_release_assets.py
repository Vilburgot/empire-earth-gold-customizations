from pathlib import Path
import json,hashlib,zipfile
W=Path.cwd();R=W/'outputs/empire-earth-gold-customizations';D=W/'outputs/windows-setup';S=W/'work/setup-build';v='2.5.0'
build=json.loads((R/'reports/windows-setup-build.json').read_text());exe=D/build['file'];assert build['version']==v and hashlib.sha256(exe.read_bytes()).hexdigest()==build['sha256']
source=D/f'NewHorizons-{v}-Corresponding-Source.zip'
with zipfile.ZipFile(source,'w',zipfile.ZIP_DEFLATED) as z:
 for name in ['ageofai-corresponding-source.zip','customizations-installer-source.zip']:z.write(S/name,name)
 for directory in ['setup','tests','tools','archive/source/new-horizons-medical-7e6164b','archive/development/medical-update','assets/ambulance','assets/ui/citizen-initiative','audio']:
  for p in (R/directory).rglob('*'):
   if p.is_file() and '__pycache__' not in p.parts and p.suffix!='.pyc':z.write(p,'new-horizons-current-source/'+p.relative_to(R).as_posix())
 for name in ['README.md','INSTALL.md','LICENSE','LICENSE-EXCEPTION','NOTICE.md','CONTRIBUTING.md','docs/20-atualizacoes-manuais.md','docs/23-guia-de-funcoes-e-jogabilidade.md','docs/25-ambulancias-misseis-e-vozes-robotizadas.md']:z.write(R/name,name)
with zipfile.ZipFile(source) as z:assert z.testzip() is None
text='''EMPIRE EARTH: NEW HORIZONS 2.5.0

Este pacote reúne todas as personalizações e o Age of AI 7e6164b. Serve para instalar sobre o jogo vanilla compatível ou atualizar diretamente versões gerenciadas 2.0.0, 2.1.0, 2.2.0, 2.3.0 e 2.4.0. Não exige instalar releases intermediárias, Python, pacotes de voz ou Age of AI separado. Funciona offline. As atualizações continuam manuais, baixadas do GitHub.

COMO INSTALAR: feche os jogos, abra EmpireEarthNewHorizons-Setup-2.5.0.exe, escolha a pasta e clique em Conferir compatibilidade e Instalar / atualizar. Abra o jogo pelo atalho habitual. Guarde a pasta .ee-gold-customizations: ela mantém os backups e permite Voltar versão, Recuperar operação e Desinstalar. Preferências do INI são preservadas; arquivos desconhecidos ou alterados são protegidos.

NOVIDADES: Ambulance produzida no Hospital desde WW1, por 500 de ouro e 800 de ferro, com tempo-base de 65 segundos. Não transporta passageiros. Após dois segundos parada, trata unidades elegíveis no alcance do hospital; o atendimento fica suspenso em movimento. Modelo militar clássico de WW1 até a Era Moderna, trocado automaticamente pelo moderno/futurista na Era Digital. Para conferir as novas tecnologias, comece uma partida nova.

Mísseis nucleares com raio destrutivo de 3,5 para 7,0 e velocidade/aceleração 20% maiores. ICBM 225 comparado em impacto contra a configuração anterior. No míssil especial do AoC 750, os atributos foram conferidos, mas o voo/impacto pela sequência normal ainda precisa de validação; o roteiro de disparo de um projétil criado separadamente não foi aprovado.

Cidadãos robôs Nano/Space do AoC com três falas humanas robotizadas masculinas e três femininas, em inglês. O base conserva 220 WAVs; o AoC armazena 226, incluindo os legados preservados para retorno. Os dois perfis robóticos usam apenas as três variantes novas de cada sexo.

Também inclui 250 cidadãos nos mapas originais ampliados, 1.000 pontos, transportes na Siege Factory, Cargo Truck com capacidade 12, Staff Car 18 a 21, Elite Units Department com sede única no AoC, Rock Thrower minerador, cotas 12/16 e os círculos de Initiative/Search Range. Initiative permite que cidadãos homens ociosos procurem minérios após 30 segundos sem ordem/carga. Search Range define o raio dessa busca: padrão 20% do lado do mapa, com opções 10, 15, 20, 30 e 40%.

Requer Windows de 64 bits e arquivos ingleses GOG reconhecidos pelo manifesto. O jogo original não está incluído. Os pacotes Python 1.0/1.1 devem ser removidos com seu instalador original antes da migração. O gerador próprio do Age of AI mantém o teto de 100 cidadãos. O motor permanece x86, com até 4 GiB de espaço virtual por processo via LAA. Multiplayer, todas as combinações de bônus, migração das novas tecnologias em saves antigos e campanhas longas não estão demonstrados por estes testes.

O EXE não tem assinatura digital. Confira SHA256SUMS.txt. Os modelos atuais das ambulâncias são simples; imagens, funcionamento e resultados estão no guia:
https://github.com/Vilburgot/empire-earth-new-horizons/blob/main/docs/25-ambulancias-misseis-e-vozes-robotizadas.md
https://github.com/Vilburgot/empire-earth-new-horizons/blob/main/INSTALL.md

Código livre para estudar, editar, incrementar e redistribuir sob GPL-3.0, preservando suas condições. Licenças e fontes correspondentes acompanham o pacote. Os áudios adicionais completos também acompanham o arquivo de fontes. O Age of AI pertence a Grille e colaboradores; o New Horizons é mantido por Vilburgot. Contribuições e forks são bem-vindos.
'''
guide=D/'LEIA-ME.txt';guide.write_text(text,encoding='utf8')
(D/'SHA256SUMS.txt').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.name+'\n' for p in [exe,source,guide]),encoding='ascii')
print(json.dumps(dict(exe=exe.name,bytes=exe.stat().st_size,sha256=build['sha256'],source_bytes=source.stat().st_size)))
