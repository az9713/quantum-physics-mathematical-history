import sympy as s
V,Vm,If,Ig,Ef,Eg=s.symbols('V Vm If Ig Ef Eg'); L=If+Ig-V-Vm+1;D=4*L-If-2*Ig
sol=s.solve([2*V+2*Vm-2*If-Ef,V-2*Ig-Eg],(If,Ig),dict=True)[0];diff=s.simplify(D.subs(sol)-(4-s.Rational(3,2)*Ef-Eg-Vm));print('superficial degree topological identity difference:',diff,'SymPy',s.__version__);assert diff==0
