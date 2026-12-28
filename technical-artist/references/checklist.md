# Checklist
## Texturas
- Pixel art: filtro nearest, sem mipmap, sem compressão com perda, escala inteira.
- Arte HD: filtro linear; mipmaps quando aparecer reduzida (3D, zoom).
- Potência de 2: exigida por alguns formatos e plataformas; confira o alvo.
- Bordas com halo: sangria de cor e modo de alpha (straight x premultiplied) coerente.
- Frestas em tiles/atlas: padding e extrude.
- Cor em sRGB; máscaras e normal maps em linear.
## Desempenho
- Draw calls: atlas e materiais compartilhados para permitir batching.
- Overdraw: recorte áreas vazias; limite camadas transparentes e partículas grandes.
- Memória: o que importa é largura x altura x formato, não o tamanho do PNG.
- Shaders: evite amostragens e ramificações desnecessárias em tela cheia, sobretudo no mobile.
