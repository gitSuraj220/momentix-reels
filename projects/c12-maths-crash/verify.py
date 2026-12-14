from sympy import *
x,y,t,a,th=symbols('x y t a theta',real=True)
ok=lambda name,cond: print(('OK  ' if cond else 'FAIL')+' '+name)
# Ch3 matrices
A=Matrix([[2,3],[1,4]]); ok('A^2-6A+5I=0', A**2-6*A+5*eye(2)==zeros(2))
A=Matrix([[3,5],[1,-1]]); ok('sym/skew', (A+A.T)/2==Matrix([[3,3],[3,-1]]) and (A-A.T)/2==Matrix([[0,2],[-2,0]]))
ok('AB', Matrix([[1,2],[0,1]])*Matrix([[3,0],[1,2]])==Matrix([[5,4],[1,2]]))
A=Matrix([[1,2],[2,1]]); ok('A^2-2A-3I', A**2-2*A-3*eye(2)==zeros(2))
# Ch4
A=Matrix([[1,1,1],[0,1,3],[1,-2,1]]); B=Matrix([6,11,0]); ok('det 9', A.det()==9); ok('sol 1,2,3', A.inv()*B==Matrix([1,2,3])); print('adj', A.adjugate())
A=Matrix([[2,3],[1,-4]]); ok('inv', A.inv()==Rational(-1,11)*Matrix([[-4,-3],[-1,2]]))
area=lambda p,q,r: Abs(p[0]*(q[1]-r[1])+q[0]*(r[1]-p[1])+r[0]*(p[1]-q[1]))/2
ok('area 7.5', area((1,0),(6,0),(4,3))==Rational(15,2)); ok('area 15', area((-2,-3),(3,2),(-1,-8))==15)
ok('2x+5y', solve([2*x+5*y-1,3*x+2*y-7],[x,y])=={x:3,y:-1})
# Ch5
ok('x^sinx', simplify(diff(x**sin(x),x)-x**sin(x)*(cos(x)*log(x)+sin(x)/x))==0)
ok('cycloid', simplify((diff(a*(1-cos(th)),th)/diff(a*(th-sin(th)),th))-cot(th/2))==0)
Y=exp(a*acos(x)); ok('e^{a acos}', simplify((1-x**2)*diff(Y,x,2)-x*diff(Y,x)-a**2*Y)==0)
ok('implicit', simplify(idiff(x**2+x*y+y**2-100,y,x)+(2*x+y)/(x+2*y))==0)
X=symbols('X'); ok('sin^-1 2x sqrt', simplify(diff(asin(2*x*sqrt(1-x**2)),x).subs(x,Rational(1,3))-2/sqrt(1-Rational(1,9)))==0)
# Ch6
f=2*x**3-3*x**2-36*x+7; ok('crit -2,3', set(solve(diff(f,x)))=={-2,3})
V=x*(18-2*x)**2; ok('box x=3 V=432', 3 in solve(diff(V,x)) and V.subs(x,3)==432)
f=2*x**3-15*x**2+36*x+1; ok('abs max/min', [f.subs(x,v) for v in (1,2,3,5)]==[24,29,28,56])
ok('cube 3.6', Rational(12*10)*Rational(9,300)==Rational(18,5))
# Ch7
c=symbols('c',positive=True)
chk=[(sin(log(x))/x,-cos(log(x))),((3*x-1)/((x-1)*(x-2)*(x-3)),log(x-1)-5*log(x-2)+4*log(x-3)),(exp(x)*(sin(x)+cos(x)),exp(x)*sin(x)),
 (1/sqrt(x**2+2*x+2),log(x+1+sqrt(x**2+2*x+2))),(x/(x**2+1),log(x**2+1)/2),(tan(x)**2,tan(x)-x),(x**2*exp(x),exp(x)*(x**2-2*x+2)),
 (1/(x**2-9),log((x-3)/(x+3))/6),(sqrt(4-x**2),x/2*sqrt(4-x**2)+2*asin(x/2)),(sin(atan(x))/(1+x**2),-cos(atan(x)))]
for i,(f,F) in enumerate(chk): ok(f'int {i}', simplify(diff(F,x)-f)==0)
ok('x/(1+sinx)=pi', abs(N(Integral(x/(1+sin(x)),(x,0,pi)))-N(pi))<1e-9)
ok('sin^2 0..pi/2', integrate(sin(x)**2,(x,0,pi/2))==pi/4); ok('(x^2+1) 0..2', integrate(x**2+1,(x,0,2))==Rational(14,3))
# Ch8
ok('ellipse 12pi', integrate(4*3*sqrt(1-x**2/16),(x,0,4))==12*pi); ok('y^2=4x x=3', simplify(2*integrate(2*sqrt(x),(x,0,3))-8*sqrt(3))==0)
ok('x^2 1..2', integrate(x**2,(x,1,2))==Rational(7,3)); ok('y^2=9x 2..4', simplify(integrate(3*sqrt(x),(x,2,4))-(16-4*sqrt(2)))==0)
ok('x^2=4y 1..4', integrate(2*sqrt(y),(y,1,4))==Rational(28,3))
# Ch9
Yf=Function('Y')
s=dsolve(Eq(Yf(x).diff(x)+2*Yf(x),sin(x))); print('DE linear:',s)
s=dsolve(Eq(x*Yf(x).diff(x)+Yf(x),x**2)); print('DE xy:',s)
ok('homog', simplify((diff(atan(y/x),x)+diff(atan(y/x),y)*((x+y)/(x-y))) - (diff(log(sqrt(x**2+y**2)),x)+diff(log(sqrt(x**2+y**2)),y)*((x+y)/(x-y))))==0)
# Ch10
ok('proj', Rational(10)/sqrt(6)==5*sqrt(6)/3)
AB=Matrix([0,1,2]); AC=Matrix([1,2,0]); ok('tri area sqrt21/2', AB.cross(AC)==Matrix([-4,2,-1]))
ok('perp unit', Matrix([1,1,1]).cross(Matrix([1,2,3]))==Matrix([1,-2,1])); ok('para sqrt42', Matrix([3,1,4]).cross(Matrix([1,-1,1])).norm()==sqrt(42))
# Ch11
b1=Matrix([1,-1,1]); b2=Matrix([2,1,2]); n=b1.cross(b2); d=Matrix([1,-3,-2])
ok('SD 3/sqrt2', Abs(d.dot(n))/n.norm()==3/sqrt(2))
b=Matrix([2,3,6]); ok('SD parallel', b.cross(Matrix([2,1,-1])).norm()/b.norm()==sqrt(293)/7)
ok('angle 8sqrt3/15', simplify(16/(sqrt(50)*sqrt(6))-8*sqrt(3)/15)==0)
ok('perp k', solve(-3*3*symbols('k')+2*symbols('k')*1+2*(-5),symbols('k'))==[Rational(-10,7)])
# Ch12 corner checks
def lp(Z,pts): return [Z(*p) for p in pts]
print('LP200x+500y', lp(lambda x,y:200*x+500*y,[(0,5),(4,3),(0,6)]))
print('LP5x+3y', lp(lambda x,y:5*x+3*y,[(0,0),(2,0),(0,3),(Rational(20,19),Rational(45,19))]))
print('corner 20/19,45/19 on both lines', 3*Rational(20,19)+5*Rational(45,19), 5*Rational(20,19)+2*Rational(45,19))
print('LP-3x+4y', lp(lambda x,y:-3*x+4*y,[(0,0),(4,0),(2,3),(0,4)]))
print('LP3x+5y', lp(lambda x,y:3*x+5*y,[(3,0),(Rational(3,2),Rational(1,2)),(0,2)]))
# Ch13
ok('bayes 35/68', (Rational(5,11))/(Rational(3,7)+Rational(5,11))==Rational(35,68))
ok('bayes 22/133', Rational(1,1000)*Rational(99,100)/(Rational(1,1000)*Rational(99,100)+Rational(999,1000)*Rational(5,1000))==Rational(22,133))
ok('hostel 9/13', Rational(18,100)/(Rational(18,100)+Rational(8,100))==Rational(9,13))
