def maximo (a, b, c):
 if a>=b>=c or a>=c>=b:
  return a
 if b>=c>=a or b>=a>=c:
  return b
 if c>=a>=b or c>=b>=a:
  return c