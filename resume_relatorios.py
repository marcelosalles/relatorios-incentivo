from datetime import datetime
from functools import reduce
from glob import glob
import pandas as pd

date_str = datetime.today().strftime("%y%m%d")

relatorios = glob('relatorios/relato*.csv')
# print(relatorios)

FORA = ['Devolvido ao Requerente',
'declaracao_projeto',
'declaracao_rt',
'destinatario',
'doc_rt',
'docs_complementares',
'from',
'memorial_sustentabilidade',
'motivo',
'nome_empreendimento',
'processParticipant',
'proprietario',
'proprietario_tds',
'terreno',
'terreno_tds',
'tramite',
'user',
'usuario_cpfcnpj',
'usuario_email',
'usuario_telefone']

# FORA_EXCEPT = ['dataset_bairro','id_bairro']  # terreno_tds

cols = []

dfs= [] 

for r in relatorios:

    df = pd.read_csv(r)
    # print(r,len(df.columns))
    
    r_cols = ['file','bairro']
    for c in df.columns:
        prefix = c.split('.')[0]
        if not prefix in FORA:
            r_cols.append(c)
                
        if c == 'terreno_tds.0.id_bairro' or c == 'terreno.0.id_bairro':
            # if c.split('.')[2] in FORA_EXCEPT:
                # r_cols.append(c)
                # # print(c)
            
            df['bairro'] = df[c] 
    
    df = df.dropna(how='all')
    df['file'] = r    
    
    cols += list(r_cols)
    
    df = df[r_cols]
    
    dfs.append(df)

combined_df = pd.concat(dfs, ignore_index=True, sort=False)
combined_df.to_csv(f"relatorios_agrupados/relatorio_{date_str}.csv", index=False)

myset = set(cols)
print(myset)
print(len(myset))

'''
motivo

'minimo_conforto_luminico_multi', 'cobertura', 'pop_estimada', 'indice_resfriamento', 'outro_construtivo', 'Devolvido ao Requerente', 'user', 'minimo_conforto_termico_multi', 'entorno_urbano', 'densidade_iluminacao', 'outro_cobertura', 'processParticipant', 'potencia_resfriamento', 'agua_chuva', 'usuario_telefone', 'area_vertical', 'percentual_acrescimo_uni', 'usuario_email', 'sistema_construtivo', 'nivel_projeto', 'created_at', 'somatorio_energia', 'descricao_certificao', 'numero_vagas_eletrico', 'numero_vagas_infra', 'Tempo com Requerente', 'docs_complementares', 'geracao_energia', 'destinatario', 'somatorio_agua', 'percentual_acrescimo_multi', 'tipo_residencia', 'somatorio_total', 'requisitos_aquecimento', 'area_horizontal', 'solar_backup', 'usuario_cpfcnpj', 'somatorio_energetico', 'Tempo com a Prefeitura', 'outro_vidro', 'etiqueta_pbe', 'Protocolado em', 'somatorio_tecnologia', 'memorial_sustentabilidade', 'Assunto', 'venezianas_externas', 'finalizar', 'indeferido', 'proprietario_tds', 'declaracao_rt', 'terreno', 'numero_andares', 'nome_empreendimento', 'outro_aquecimento', 'somatorio_urbano', 'tecnologia_materiais', 'infra_civil', 'fluido_refrigerante', 'motivo', 'agua_cinza', 'descricao_infra', 'superior_conforto_termico_multi', 'observacoes', 'from', 'certificacao_ambiental', 'Encerrado em', 'area_torre', 'Número do Processo', 'Status', 'solar_fracao', 'declaracao_projeto', 'intermed_conforto_termico_multi', 'gestao_agua', 'numero_vagas', 'terreno_tds', 'area_construida', 'numero_pavimentos', 'agua_potavel', 'proprietario', 'tramite', 'potencia_prevista', 'conforto_luminico_uni', 'percentual_consumo', 'doc_rt', 'created_at_iso', 'vidro_abertura', 'area_util', 'eficiencia_energetica', 'area_permeavel', 'area_garagem', 'conforto_termico_uni', 'Tempo de Trâmite', 'radio_luminico_multi', 'potencia_sistema', 'superior_conforto_luminico_multi', 'intermed_conforto_luminico_multi', 'aquecimento'
'''
