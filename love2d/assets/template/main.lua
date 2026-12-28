local W, H = 320, 180
local canvas
local player = { x = 150, y = 80, w = 12, h = 12, vel = 90 }

function love.load()
  love.graphics.setDefaultFilter("nearest", "nearest")
  canvas = love.graphics.newCanvas(W, H)
end

function love.update(dt)
  local dx, dy = 0, 0
  if love.keyboard.isDown("a", "left") then dx = dx - 1 end
  if love.keyboard.isDown("d", "right") then dx = dx + 1 end
  if love.keyboard.isDown("w", "up") then dy = dy - 1 end
  if love.keyboard.isDown("s", "down") then dy = dy + 1 end
  if dx ~= 0 and dy ~= 0 then dx, dy = dx * 0.7071, dy * 0.7071 end
  player.x = math.max(0, math.min(W - player.w, player.x + dx * player.vel * dt))
  player.y = math.max(0, math.min(H - player.h, player.y + dy * player.vel * dt))
end

function love.draw()
  love.graphics.setCanvas(canvas)
  love.graphics.clear(0.1, 0.1, 0.15)
  love.graphics.setColor(0.9, 0.7, 0.3)
  love.graphics.rectangle("fill", math.floor(player.x), math.floor(player.y), player.w, player.h)
  love.graphics.setColor(1, 1, 1)
  love.graphics.setCanvas()

  local ww, wh = love.graphics.getDimensions()
  local s = math.min(ww / W, wh / H)
  love.graphics.draw(canvas, (ww - W * s) / 2, (wh - H * s) / 2, 0, s, s)
end

function love.keypressed(key)
  if key == "escape" then love.event.quit() end
end
