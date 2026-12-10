import numpy as np, math
for e in (0,.3,.8,.99):
 s=1-e*e;eps=np.diag([s**-.5,s**-.5,s**-1.5]);mui=np.diag([s**-.5,s**-.5,s**.5])
 for ang in (0,.3,math.pi/2):
  x,z=math.sin(ang),math.cos(ang);cross=np.array([[0,-z,0],[z,0,-x],[0,x,0]])
  vals=np.sort(np.linalg.eigvals(np.linalg.solve(eps,-cross@mui@cross)).real);target=math.cos(ang)**2+s*math.sin(ang)**2
  assert abs(vals[0])<1e-12 and max(abs(vals[1:]-target))<1e-12
print('PASS: 12 constant-electric backgrounds/directions, two transverse speeds and zero gauge mode')
