"""Reconstrói índices da divisão pública, após conferência de fingerprint.

O arquivo recriado NÃO é uma cópia binária do original ausente no ZIP.
"""
from pathlib import Path
import json,sys
import numpy as np

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'codigos'))
import experimentos_norberto_bertimbau as exp

cfg=json.loads((ROOT/'outputs/experimentos_contexto_longo/norberto_base_8192/config_experimento.json').read_text(encoding='utf-8'))
recorte,it,iv,ie,fingerprint=exp.carregar_dados()
assert fingerprint==cfg['fingerprint'], 'Base pública modificada: fingerprint divergente. NÃO salvar índices.'
assert (len(it),len(iv),len(ie))==(55864,11971,11971)
destino=ROOT/'outputs/experimentos_contexto_longo/indices_divisao_42.npz'
if destino.exists(): raise FileExistsError('Já existe arquivo de índices; não sobrescrever.')
np.savez_compressed(destino,treino=it,validacao=iv,teste_reservado=ie)
print('Índices RECONSTRUÍDOS E VERIFICADOS:',destino)
