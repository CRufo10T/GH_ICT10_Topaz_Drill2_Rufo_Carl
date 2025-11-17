from pyscript import display
Glee = {'Jalaine', 'Carl', 'Sang', 'Skyler'}
SocSci = {'AJ', 'Miguel', 'Carl'}

display( Glee|SocSci , target= 'one') #Union
display( Glee & SocSci , target= 'both')
display( Glee - SocSci , target= 'first')
display (SocSci- Glee, target= 'second')
display( Glee ^ SocSci , target= 'output')