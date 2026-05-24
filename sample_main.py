import Cinema_ShoeTime

def setting(app):
  app.set_color(0, 0, 0)
  app.background()
  
  app.set_color(255, 255, 255) 
  app.background()
  
x, y = 0, 0

def ad_lib(app):
  global x, y
  
  app.set_color(255, 255, 255) 
  app.background()

  if app.before_Arrow_keys[0] == 1:
    x = x - 1
  if app.before_Arrow_keys[1] == 1:
    x = x + 1
  if app.before_Arrow_keys[2] == 1:
    y = y - 1
  if app.before_Arrow_keys[3] == 1:
    y = y + 1
    
  app.set_color(0, 0, 0) 
  app.rect(x, y)
  
  print(f"Player Position: X={x}, Y={y}")

  if app.before_Escape == 1:
    app.running = False

if __name__ == '__main__':
  game = Cinema_ShoeTime.Cinema_ShowTime(20, 10, 25, Window_title="CinemaShowTime Demo")