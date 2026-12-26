# -*- coding: latin-1 -*-
"""
Cria uma imagem com vários gradientes de cores
"""
import Image
# Módulo de desenho
import ImageDraw
# Largura e altura
l, a = 512, 512
# Cria uma imagem nova com fundo branco
imagem = Image.new('RGBA', (l, a), 'white')
# O objeto desenho age sobre o objeto imagem
desenho = ImageDraw.Draw(imagem)
# Calcula a largura da faixa de cor
faixa = l / 256
# Desenha um gradiente de cor
for i in xrange(0, l):
# Calcula a cor da linha
    rgb = (0.25 * i / faixa, 0.5 * i / faixa, i / faixa)
    cor = '#%02x%02x%02x' % rgb
# Desenha uma linha colorida
# Primeiro argumento é uma tupla com
# as coordenadas de inicio e fim da linha
#Processamento de imagem 243
    desenho.line((0, i, l, i), fill=cor)
# Copia e cola recortes invertidos do gradiente
for i in xrange(l, l / 2, -l / 10):
# Tamanho do recorte
    area = (l - i, a - i, i, i)
# Copia e inverte
    flip = Image.FLIP_TOP_BOTTOM
    recorte = imagem.crop(area).transpose(flip)
# Cola de volta na imagem original
    imagem.paste(recorte, area)
# Salva como arquivo PNG
    imagem.save('desenho.png', 'PNG')
