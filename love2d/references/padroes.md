# Padrões LÖVE 11.x

## Estados
```lua
local estado
local function trocar(novo, ...)
  estado = novo
  if estado.enter then estado.enter(...) end
end
function love.update(dt) estado.update(dt) end
function love.draw() estado.draw() end
```

## Colisão AABB
```lua
local function colide(a, b)
  return a.x < b.x + b.w and b.x < a.x + a.w
     and a.y < b.y + b.h and b.y < a.y + a.h
end
```
Contra paredes, mova e resolva um eixo por vez. Objetos rápidos precisam de passos menores.

## Animação
```lua
local quads, t = {}, 0
for i = 0, 3 do
  quads[#quads + 1] = love.graphics.newQuad(i * 16, 0, 16, 16, folha:getDimensions())
end
-- update: t = t + dt
-- draw:   love.graphics.draw(folha, quads[math.floor(t * 8) % #quads + 1], x, y)
```

## Câmera
```lua
love.graphics.push()
love.graphics.translate(math.floor(W / 2 - p.x), math.floor(H / 2 - p.y))
desenharMundo()
love.graphics.pop()
desenharHUD()
```

## Entrada
`love.keypressed` para ações de um toque (pulo); `isDown` para contínuas. Controle: `love.gamepadpressed` e `joystick:getGamepadAxis`, com zona morta.

## Áudio
```lua
local pulo = love.audio.newSource("assets/sfx_player_pulo_01.wav", "static")
local musica = love.audio.newSource("assets/mus_fase_01.ogg", "stream")
musica:setLooping(true); musica:play()
local s = pulo:clone(); s:setPitch(0.95 + love.math.random() * 0.1); s:play()
```

## Save
```lua
love.filesystem.write("save.txt", tostring(pontos))
local pontos = tonumber((love.filesystem.read("save.txt"))) or 0
```
Para tabelas, use uma biblioteca JSON aprovada.

## Depuração
`t.console = true` no Windows; `love.timer.getFPS()` e `love.graphics.getStats()` na tela.
