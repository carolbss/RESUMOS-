# Reorganiza o índice carolzita por órgão (pasta). Uso: python3 orgaos.py index.html
import re,sys
ORDEM=[
 ('Vesícula & Vias Biliares',['colecistite','coledocolitiase','polipos_vesicula','biliar_acalculosa','neoplasias_vias_biliares','colangite']),
 ('Fígado',['figado','trissegmentectomia']),
 ('Pâncreas',['pancrea','duodenopancreatectomia']),
 ('Esôfago',['esofag']),
 ('Estômago & Duodeno',['ulcera_peptica','neoplasia_gastrica','gist','bariatrica']),
 ('Intestino Delgado',['crohn','obstrucao_intestinal','fistulas_digestivas','fundamentos_ressecao']),
 ('Apêndice',['apendicectomia']),
 ('Cólon, Reto & Ânus',['retocolite','neoplasia_colorretal','diverticulite','colectomia_direita','doencas_orificiais','estomas','ligaduras_vasculares']),
 ('Peritônio & Mesentério',['peritonio_mesenterio']),
 ('Hérnias & Parede Abdominal',['hernia']),
 ('Baço & Adrenal',['baco_adrenal']),
 ('Tireoide & Pescoço',['tireoide']),
 ('Mama',['mamaria']),
 ('Pele & Partes Moles',['melanoma','plastica','cancer_pele']),
 ('Pulmão, Pleura & Mediastino',['cirurgia_toracica','lobectomia','mediastino']),
 ('Aorta',['aaa_','dissecao_aorta','aorta_toracica']),
 ('Artérias Periféricas & Viscerais',['daop','isquemia_aguda','isquemia_mesenterica','carotidea','aneurismas_perifericos','trauma_vascular','vasculites','pe_diabetico','amputacoes']),
 ('Veias & Linfáticos',['tvp','venosa_cronica','tep_anticoagulacao','linfedema']),
 ('Acesso Vascular',['portocath','fistula_arteriovenosa','fav_']),
 ('Transplantes',['transplantes']),
 ('Abdome Agudo & Hemorragia Digestiva',['abdome_agudo','hemorragia_digestiva']),
 ('Trauma',['atls','trauma_abdominal','trauma_pelve','queimaduras','pcr_morte']),
 ('Choque & Fisiologia',['choque','resposta_metabolica']),
 ('Perioperatório & Técnica',['acerto','complicacoes_perioperatorias','instrumentos','tecnica_operatoria','cicatrizacao','nutricao_enteral','anestesia','avaliacao_preoperatoria','pneumoperitonio']),
 ('Radiologia',['tomografia']),
]
def orgao(arq):
  a=arq.lower()
  for g,ks in ORDEM:
    if any(k in a for k in ks): return g
  return None
if __name__=='__main__':
  f=sys.argv[1];s=open(f,encoding='utf-8').read()
  i0=s.index('const RESUMOS = [');i1=s.index('\n  ];',i0)
  body=s[i0+len('const RESUMOS = ['):i1]
  lines=[l for l in body.split('\n') if l.strip()]
  ent=[]
  for l in lines:
    m=re.search(r"arquivo:'([^']*)'",l)
    g=orgao(m.group(1)) if m else None
    if not g: print('SEM ÓRGÃO:',l[:120]);g=re.search(r"grupo:'([^']*)'",l).group(1)
    l=re.sub(r"grupo:'[^']*'","grupo:'"+g.replace("'","\\'")+"'",l)
    if not l.rstrip().endswith(','): l=l.rstrip()+','
    ent.append((g,l))
  rank={g:i for i,(g,_) in enumerate(ORDEM)}
  ent=[e for _,e in sorted(enumerate(ent),key=lambda x:(rank.get(x[1][0],99),x[0]))]
  out='\n'.join(l for _,l in ent).rstrip(',')
  s=s[:i0]+'const RESUMOS = [\n'+out+s[i1:]
  open(f,'w',encoding='utf-8').write(s)
  from collections import Counter
  for g,n in Counter(g for g,_ in ent).items(): print(n,g)
