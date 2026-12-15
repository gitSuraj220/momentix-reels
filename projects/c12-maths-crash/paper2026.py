# CBSE Class 12 Mathematics Board Exam 2026 — Q.P. Code 65/1/1 (Series 1PQRS), transcribed from the official CBSE paper.
# Answers verified against the official CBSE Marking Scheme 65/1/1 (2025-26) and checked in sympy.
# Each item: (no, marks, chapter, question_html, options or None, solution_steps [(text, mark)], answer)
P = dict(title='CBSE Board Paper 2026', code='Q.P. Code 65/1/1 · Series 1PQRS · Mathematics (041)', src='Source: Central Board of Secondary Education (cbse.gov.in) · Solutions: Momentix, verified with the CBSE marking scheme')
Q = []
A = lambda *o: list(o)
Q += [
 (1, 1, 2, r'If $2\cos^{-1}x=y$, then', A(r'$0\le y\le\pi$', r'$-\pi\le y\le\pi$', r'$0\le y\le2\pi$', r'$-\pi\le y\le0$'), [(r'$0\le\cos^{-1}x\le\pi\Rightarrow0\le 2\cos^{-1}x\le2\pi$', '1')], '(C)'),
 (2, 1, 3, r'Which of the following cannot be the order of a row-matrix?', A(r'$2\times1$', r'$1\times2$', r'$1\times1$', r'$1\times n$'), [(r'A row matrix has exactly one row: order $1\times n$', '1')], '(A)'),
 (3, 1, 3, r"Which of the following properties is/are true for two matrices of suitable orders? (i) $(A+B)'=A'+B'$ (ii) $(A-B)'=B'-A'$ (iii) $(AB)'=A'B'$ (iv) $(kAB)'=kB'A'$ ($k$ is a scalar)", A('(i) only', '(i), (ii) and (iii)', '(i) and (ii)', '(i) and (iv)'), [(r"$(A-B)'=A'-B'$ and $(AB)'=B'A'$, so (ii), (iii) are false", '1')], '(D)'),
 (4, 1, 4, r'If $\Delta_1=\begin{vmatrix}1&0&0\\0&2&0\\0&0&3\end{vmatrix}$ and $\Delta_2=\begin{vmatrix}0&2&0\\1&0&0\\0&0&6\end{vmatrix}$, then', A(r'$\Delta_1=2\Delta_2$', r'$\Delta_2=-2\Delta_1$', r'$\Delta_1=\Delta_2$', r'$\Delta_2=-\Delta_1$'), [(r'$\Delta_1=6$, $\Delta_2=-2(6-0)=-12=-2\Delta_1$', '1')], '(B)'),
 (5, 1, 4, r'One of the values of $x$ for which $\begin{vmatrix}\cos x&\sin x\\-\cos x&\sin x\end{vmatrix}=1$ is', A('0', r'$\tfrac{\pi}{4}$', r'$\tfrac{\pi}{3}$', r'$\tfrac{\pi}{2}$'), [(r'$2\sin x\cos x=\sin2x=1\Rightarrow x=\tfrac{\pi}{4}$', '1')], '(B)'),
 (6, 1, 3, r'If A and B are skew symmetric matrices of same order, then which of the following matrices is also skew symmetric?', A('AB', 'AB + BA', r'$(A+B)^2$', 'A − B'), [(r"$(A-B)'=A'-B'=-A+B=-(A-B)$", '1')], '(D)'),
 (7, 1, 6, r'The least value of $f(x)=x^3-12x,\ x\in[0,3]$ is', A('−16', '−9', '0', '16'), [(r"$f'=3x^2-12=0\Rightarrow x=2$; $f(0)=0,\ f(2)=-16,\ f(3)=-9$", '1')], '(A)'),
 (8, 1, 7, r'If $\int\dfrac{3ax}{b^2+c^2x^2}dx=A\log|b^2+c^2x^2|+K$, then the value of A is', A('3a', r'$\tfrac{3a}{2b^2}$', r'$\tfrac{3a}{b^2c^2}$', r'$\tfrac{3a}{2c^2}$'), [(r'$\dfrac{3a}{2c^2}\int\dfrac{2c^2x}{b^2+c^2x^2}dx=\dfrac{3a}{2c^2}\log|b^2+c^2x^2|$', '1')], '(D)'),
 (9, 1, 7, r'The value of $\displaystyle\int_{-1}^{1}\frac{x^3}{x^2+2|x|+1}dx$ is', A('0', 'log 2', '2 log 2', r'$\tfrac12\log2$'), [(r'Integrand is odd ⇒ integral $=0$', '1')], '(A)'),
 (10, 1, 8, r'The area bounded by the curve $y=x|x|$, x-axis and the ordinates $x=-1$ and $x=1$ is given by', A('0', r'$\tfrac13$', r'$\tfrac23$', r'$\tfrac43$'), [(r'Area $=2\int_0^1x^2dx=\tfrac23$', '1')], '(C)'),
 (11, 1, 9, r'The integrating factor of the differential equation $R\dfrac{dx}{dy}+Px=Q$ where P, Q, R are functions of y is', A(r'$e^{\int\frac PQdy}$', r'$e^{\int Pdy}$', r'$e^{\int\frac PRdy}$', r'$e^{\int\frac PRdx}$'), [(r'$\dfrac{dx}{dy}+\dfrac PRx=\dfrac QR$ ⇒ I.F. $=e^{\int\frac PRdy}$', '1')], '(C)'),
 (12, 1, 9, r'The order and degree of the differential equation $\dfrac{d}{dx}(e^{y})=0$ respectively are', A('0, 1', '1, 1', '2, 1', '1, not defined'), [(r'$e^{y}\dfrac{dy}{dx}=0$: order 1, degree 1', '1')], '(B)'),
 (13, 1, 10, r'The value of p for which vectors $\hat i+2\hat j+3\hat k$ and $2\hat i-p\hat j+\hat k$ are perpendicular to each other is', A('0', '1', r'$\tfrac52$', r'$-\tfrac52$'), [(r'$2-2p+3=0\Rightarrow p=\tfrac52$', '1')], '(C)'),
 (14, 1, 10, r'The value of m for which the points with position vectors $-\hat i-\hat j+2\hat k$, $2\hat i+m\hat j+5\hat k$ and $3\hat i+11\hat j+6\hat k$ are collinear, is', A('8', '−8', '2', r'$\tfrac52$'), [(r'$\overrightarrow{AB}=(3,m+1,3)$, $\overrightarrow{AC}=(4,12,4)$ proportional ⇒ $\tfrac{m+1}{12}=\tfrac34\Rightarrow m=8$', '1')], '(A)'),
 (15, 1, 10, r'If $|\vec a|=8,\ |\vec b|=3$ and $|\vec a\times\vec b|=12$, then the value of $|\vec a\cdot\vec b|$', A(r'$6\sqrt3$', r'$8\sqrt3$', r'$12\sqrt3$', r'$3\sqrt{12}$'), [(r'$|\vec a\cdot\vec b|^2=|\vec a|^2|\vec b|^2-|\vec a\times\vec b|^2=576-144=432$', '1')], '(C)'),
 (16, 1, 11, r'The length of perpendicular drawn from point $(2,5,7)$ on line $\dfrac x1=\dfrac y0=\dfrac z0$ is', A('2', '5', r'$\sqrt{74}$', r'$\sqrt{78}$'), [(r'The line is the x-axis: distance $=\sqrt{5^2+7^2}=\sqrt{74}$', '1')], '(C)'),
 (17, 1, 12, r'The feasible region of an LPP with objective function $Z=5x+7y$ has corner points $(0,0),(0,2),(3,4),(7,0)$ [figure in the paper]. The maximum value of Z − minimum value of Z is', A('8', '29', '35', '43'), [(r'$Z=0,\ 14,\ 43,\ 35$ ⇒ $43-0=43$', '1')], '(D)'),
 (18, 1, 12, r'The degree of an objective function of a linear programming problem is', A('0', '1', '2', 'Any natural number'), [('Objective function is linear', '1')], '(B)'),
 (19, 1, 13, r'<b>Assertion (A):</b> In an experiment of throwing an unbiased die, the probability of getting a prime number given that number appearing on the die being odd is $\tfrac23$. <b>Reason (R):</b> For any two events A and B, $P(A|B)=\dfrac{P(A\cup B)}{P(B)}$.', 'AR', [(r'Odd $\{1,3,5\}$, prime & odd $\{3,5\}$ ⇒ $\tfrac23$ ✓; R is false ($P(A\cap B)$, not $\cup$)', '1')], '(C)'),
 (20, 1, 11, r"<b>Assertion (A):</b> Lines given by $x=py+q,\ z=ry+s$ and $x=p'y+q',\ z=r'y+s'$ are perpendicular to each other when $pp'+rr'=1$. <b>Reason (R):</b> Two lines $\vec r=\vec a_1+\lambda\vec b_1$ and $\vec r=\vec a_2+\mu\vec b_2$ are perpendicular to each other if $\vec b_1\cdot\vec b_2=0$.", 'AR', [(r"Directions $(p,1,r),(p',1,r')$: $pp'+1+rr'=0\Rightarrow pp'+rr'=-1$. A false, R true", '1')], '(D)'),
]
Q += [
 (21, 2, 5, r'(a) Check whether $f(x)=\begin{cases}\dfrac{|x-3|}{2(x-3)},&x<3\\[4pt]\dfrac{x-6}{6},&x\ge3\end{cases}$ is continuous at $x=3$ or not. <br><b>OR</b> (b) If $\sqrt3(x^2+y^2)=4xy$, then find $\dfrac{dy}{dx}$ at $\left(\tfrac12,\tfrac{\sqrt3}{2}\right)$.', None, [
   (r'(a) LHL $=\lim_{x\to3^-}\dfrac{-(x-3)}{2(x-3)}=-\tfrac12$', '½'), (r'RHL $=f(3)=\tfrac{3-6}{6}=-\tfrac12$', '1'), (r'LHL = RHL = f(3) ⇒ continuous at $x=3$', '½'),
   (r'(b) $\sqrt3(2x+2y\,y^{\prime})=4y+4x\,y^{\prime}\Rightarrow y^{\prime}=\dfrac{2y-\sqrt3x}{\sqrt3y-2x}$', '1'), (r'At $\left(\tfrac12,\tfrac{\sqrt3}2\right)$: $y^{\prime}=\dfrac{\sqrt3-\frac{\sqrt3}2}{\frac32-1}=\sqrt3$', '1')], '(a) Continuous · (b) √3'),
 (22, 2, 6, r'A room freshner bottle in the shape of an inverted cone sprays the perfume such that volume decreases at a steady rate of 1 mm³/min. Find the rate at which level of perfume is dropping when the level is 10 mm, if the semi-vertical angle of the bottle is $\tfrac{\pi}{6}$.', None, [
   (r'$r=h\tan\tfrac\pi6=\tfrac{h}{\sqrt3}$, $V=\tfrac13\pi r^2h=\tfrac{\pi h^3}{9}$', '½'), (r'$\tfrac{dV}{dt}=\tfrac{\pi h^2}{3}\tfrac{dh}{dt}=-1$', '1'), (r'At $h=10$: $\tfrac{dh}{dt}=-\tfrac{3}{100\pi}$ mm/min', '½')], 'Level drops at 3/(100π) mm/min'),
 (23, 2, 10, r'Find the vector of magnitude 14 in the direction of $\overrightarrow{QP}$, where P and Q are the points $(1,3,2)$ and $(-1,0,8)$ respectively.', None, [
   (r'$\overrightarrow{QP}=2\hat i+3\hat j-6\hat k$, $|\overrightarrow{QP}|=7$', '1'), (r'Required vector $=14\cdot\tfrac17(2\hat i+3\hat j-6\hat k)=4\hat i+6\hat j-12\hat k$', '1')], '4î + 6ĵ − 12k̂'),
 (24, 2, 10, r'Vectors $\vec a=3\hat i-2\hat j+2\hat k$ and $\vec b=\hat i+2\hat k$ represent the two adjacent sides of a parallelogram. Find the vectors representing its diagonals and hence find their lengths.', None, [
   (r'$\vec a+\vec b=4\hat i-2\hat j+4\hat k$, length $6$', '1'), (r'$\vec a-\vec b=2\hat i-2\hat j$, length $2\sqrt2$', '1')], 'Lengths 6 and 2√2'),
 (25, 2, 2, r'(a) Simplify: $\tan^{-1}\left(\dfrac{\cos2x-\sin2x}{\cos2x+\sin2x}\right),\ 0<x<\tfrac\pi4$. <b>OR</b> (b) Evaluate: $\tan\left(\sin^{-1}1-\cos^{-1}\left(-\tfrac12\right)\right)$', None, [
   (r'(a) Divide by $\cos2x$: $\tan^{-1}\dfrac{1-\tan2x}{1+\tan2x}=\tan^{-1}\tan\left(\tfrac\pi4-2x\right)$', '1'), (r'$=\tfrac\pi4-2x$ (since it lies in $(-\tfrac\pi4,\tfrac\pi4)$)', '1'),
   (r'(b) $\tan\left(\tfrac\pi2-\tfrac{2\pi}3\right)=\tan\left(-\tfrac\pi6\right)=-\tfrac1{\sqrt3}$', '2')], '(a) π/4 − 2x · (b) −1/√3'),
]
Q += [
 (26, 3, 7, r'Evaluate: $\displaystyle\int_0^1x\tan^{-1}x\,dx$', None, [
   (r'By parts: $\left[\tfrac{x^2}2\tan^{-1}x\right]_0^1-\tfrac12\int_0^1\tfrac{x^2}{1+x^2}dx$', '1'), (r'$=\tfrac\pi8-\tfrac12\left[x-\tan^{-1}x\right]_0^1$', '1'), (r'$=\tfrac\pi8-\tfrac12\left(1-\tfrac\pi4\right)=\tfrac\pi4-\tfrac12$', '1')], 'π/4 − 1/2'),
 (27, 3, 7, r'(a) Find $\int\sqrt{\dfrac{x+2}{x-2}}\,dx$ <b>OR</b> (b) Find: $\int\dfrac{x^2}{(x^2+9)(x^2+16)}dx$', None, [
   (r'(a) $=\int\dfrac{x+2}{\sqrt{x^2-4}}dx=\int\dfrac{x}{\sqrt{x^2-4}}dx+2\int\dfrac{dx}{\sqrt{x^2-4}}$', '1'), (r'$=\sqrt{x^2-4}+2\log\left|x+\sqrt{x^2-4}\right|+C$', '2'),
   (r'(b) Put $x^2=t$: $\dfrac{t}{(t+9)(t+16)}=\dfrac{-9/7}{t+9}+\dfrac{16/7}{t+16}$', '1½'), (r'$=-\tfrac37\tan^{-1}\tfrac x3+\tfrac47\tan^{-1}\tfrac x4+C$', '1½')], r'(a) $\sqrt{x^2-4}+2\log|x+\sqrt{x^2-4}|+C$ · (b) $-\frac37\tan^{-1}\frac x3+\frac47\tan^{-1}\frac x4+C$'),
 (28, 3, 7, r'If $I_1=\displaystyle\int_{-\pi/4}^{\pi/4}\frac{dx}{1+\cos2x}$ and $I_2=\displaystyle\int_{-1/2}^{1/2}|x|dx$, then show that $I_1-4I_2=0$.', None, [
   (r'$I_1=\int_{-\pi/4}^{\pi/4}\tfrac12\sec^2x\,dx=\tfrac12[\tan x]_{-\pi/4}^{\pi/4}=1$', '1½'), (r'$I_2=2\int_0^{1/2}x\,dx=\tfrac14$', '1'), (r'$I_1-4I_2=1-1=0$', '½')], 'Shown'),
 (29, 3, 9, r'(a) Find the general solution of $x^2\dfrac{dy}{dx}=x^2+xy+y^2$ <b>OR</b> (b) Find the particular solution of $xy\dfrac{dy}{dx}=(x+2)(y+2)$, given that $y(1)=-1$.', None, [
   (r'(a) Homogeneous; $y=vx$: $v+x\dfrac{dv}{dx}=1+v+v^2$', '1'), (r'$\int\dfrac{dv}{1+v^2}=\int\dfrac{dx}x$', '1'), (r'$\tan^{-1}\dfrac yx=\log|x|+C$', '1'),
   (r'(b) $\left(1-\dfrac{2}{y+2}\right)dy=\left(1+\dfrac2x\right)dx$', '1'), (r'$y-2\log|y+2|=x+2\log|x|+C$', '1'), (r'$y(1)=-1\Rightarrow C=-2$: $y-2\log|y+2|=x+2\log|x|-2$', '1')], r'(a) $\tan^{-1}\frac yx=\log|x|+C$ · (b) $y-2\log|y+2|=x+2\log|x|-2$'),
 (30, 3, 12, r'Solve graphically: Minimize $Z=13x-15y$ subject to $x+y\le7,\ 2x-3y+6\ge0,\ x\ge0,\ y\ge0$.', None, [
   (r'Corner points: $(0,0),(7,0),(3,4),(0,2)$ [$x+y=7$ meets $2x-3y=-6$ at $(3,4)$]', '1½'), (r'$Z=0,\ 91,\ -21,\ -30$', '1'), (r'Minimum $Z=-30$ at $(0,2)$', '½')], 'Min −30 at (0, 2)'),
 (31, 3, 13, r'(a) Bag I: 3 red, 4 white; bag II: 8 red, 6 white. A die is thrown; if it shows a number less than 3, a ball is drawn from bag I, otherwise from bag II. Find the probability that the ball drawn is red. <b>OR</b> (b) The probability of simultaneous occurrence of at least one of X, Y is a; the probability that exactly one occurs is b. Prove $P(X^{\prime})+P(Y^{\prime})=2-2a+b$.', None, [
   (r'(a) $P(\text{I})=\tfrac13,\ P(\text{II})=\tfrac23$', '1'), (r'$P(R)=\tfrac13\cdot\tfrac37+\tfrac23\cdot\tfrac8{14}=\tfrac17+\tfrac8{21}=\tfrac{11}{21}$', '2'),
   (r'(b) $P(X\cup Y)=a$, $P(X\cup Y)-P(X\cap Y)=b\Rightarrow P(X\cap Y)=a-b$', '1½'), (r"$P(X')+P(Y')=2-[P(X\cup Y)+P(X\cap Y)]=2-(2a-b)$", '1½')], '(a) 11/21'),
]
Q += [
 (32, 5, 1, r'(a) $R=\{(x,y): |x-y|$ is divisible by a prime number $p$, $x,y\in\mathbb Z\}$ on $\mathbb Z$. Check whether R is an equivalence relation. <b>OR</b> (b) $f:\mathbb R-\{\tfrac35\}\to\mathbb R-\{\tfrac35\}$, $f(x)=\dfrac{3x+2}{5x-3}$. Show that f is one-one and onto.', None, [
   (r'(a) Reflexive: $|x-x|=0$ divisible by $p$', '1'), (r'Symmetric: $|x-y|=|y-x|$', '1½'), (r'Transitive: $x-z=(x-y)+(y-z)$ divisible by $p$ ⇒ equivalence relation', '2½'),
   (r'(b) One-one: $f(x_1)=f(x_2)\Rightarrow-19x_1=-19x_2\Rightarrow x_1=x_2$', '2'), (r'Onto: $y=\dfrac{3x+2}{5x-3}\Rightarrow x=\dfrac{3y+2}{5y-3}\in\mathbb R-\{\tfrac35\}$ and $f(x)=y$', '3')], 'Equivalence / one-one & onto'),
 (33, 5, 4, r'(a) If $A=\begin{bmatrix}0&2&1\\-2&-1&-2\\1&-1&0\end{bmatrix}$, find $A^{-1}$ and use it to solve: $-2y+z=7,\ 2x-y-z=8,\ x-2y=10$. <b>OR</b> (b) If $\begin{bmatrix}3&-1&\sin3x\\-7&4&\cos2x\\-11&7&2\end{bmatrix}$ is singular, find all values of $x\in[0,\tfrac\pi2]$.', None, [
   (r"(a) $|A|=-1$; $A^{-1}=\begin{bmatrix}2&1&3\\2&1&2\\-3&-2&-4\end{bmatrix}$", '2'), (r"Coefficient matrix $=A'$, so $X=(A^{-1})'B=\begin{bmatrix}2&2&-3\\1&1&-2\\3&2&-4\end{bmatrix}\begin{bmatrix}7\\8\\10\end{bmatrix}$", '2'), (r'$x=0,\ y=-5,\ z=-3$', '1'),
   (r'(b) $|M|=10-10\cos2x-5\sin3x=0$', '2'), (r'$\Rightarrow 4\sin^2x=3\sin x-4\sin^3x\Rightarrow\sin x(2\sin x-1)(2\sin x+3)=0$', '2'), (r'$x=0,\ \tfrac\pi6$', '1')], '(a) x = 0, y = −5, z = −3 · (b) 0, π/6'),
 (34, 5, 5, r'If $x=\cos t,\ y=\cos mt$, prove that $(1-x^2)\dfrac{d^2y}{dx^2}-x\dfrac{dy}{dx}+m^2y=0$.', None, [
   (r'$\dfrac{dy}{dx}=\dfrac{m\sin mt}{\sin t}$ ⇒ $\sin t\,\dfrac{dy}{dx}=m\sin mt$', '1½'), (r'Square: $(1-x^2)\left(\dfrac{dy}{dx}\right)^2=m^2(1-y^2)$', '1½'),
   (r'Differentiate: $2(1-x^2)y_1y_2-2xy_1^2=-2m^2yy_1$', '1½'), (r'Divide by $2y_1$: $(1-x^2)y_2-xy_1+m^2y=0$', '½')], 'Proved'),
 (35, 5, 11, r'Check whether the lines $\dfrac{x-1}2=\dfrac{y-2}3=\dfrac{z-3}4$ and $\dfrac{x-4}5=\dfrac{y-1}2=z$ are parallel or not. If parallel, find the distance between them, otherwise find their point of intersection, if intersecting.', None, [
   (r'Directions $(2,3,4)$ and $(5,2,1)$ not proportional ⇒ not parallel', '1'), (r'General points $(2\lambda+1,3\lambda+2,4\lambda+3)$ and $(5\mu+4,2\mu+1,\mu)$', '1'),
   (r'Equate: $\mu=4\lambda+3$, $3\lambda+2=2\mu+1\Rightarrow\lambda=-1,\ \mu=-1$; first coordinates $-1=-1$ ✓', '2'), (r'Point of intersection $(-1,-1,-1)$', '1')], 'Intersect at (−1, −1, −1)'),
]
Q += [
 (36, 4, 6, r'CASE: An online delivery company has 5000 subscribers paying ₹300 each per year. For every ₹1 increase in fee, ten subscribers will discontinue. The fee is increased by ₹x. (i) How many subscribers discontinue? (ii) Express revenue R(x). (iii)(a) Find x for which R(x) is maximum. <b>OR</b> (iii)(b) Find the sub-intervals of (0, 5000) in which R(x) is increasing and decreasing.', None, [
   (r'(i) $10x$', '1'), (r'(ii) $R(x)=(5000-10x)(300+x)$', '1'), (r"(iii)(a) $R'(x)=2000-20x=0\Rightarrow x=100$; $R''=-20<0$ ⇒ maximum", '2'),
   (r"(iii)(b) Increasing on $(0,100)$ [$R'>0$]; decreasing on $(100,5000)$ [$R'<0$]", '2')], 'x = 100'),
 (37, 4, 13, r'CASE: One first prize ₹3,00,000, two second prizes ₹2,00,000 each and three third prizes ₹50,000 each; 1,00,000 tickets sold. Rohan bought one ticket. (i) Possible amounts? (ii)(a) P(wins at least ₹2,00,000)? <b>OR</b> (ii)(b) P(wins nothing)? (iii) In another jackpot (₹5,00,000, chance 1 in 1,00,000) he also bought a ticket. Find P(he wins on exactly one ticket).', None, [
   (r'(i) ₹3,00,000, ₹2,00,000, ₹50,000', '1'), (r'(ii)(a) $\tfrac{3}{100000}$', '2'), (r'(ii)(b) $1-\tfrac6{100000}=\tfrac{49997}{50000}$', '2'),
   (r'(iii) $\tfrac{6}{10^5}\cdot\tfrac{99999}{10^5}+\tfrac{99994}{10^5}\cdot\tfrac1{10^5}=\tfrac{699988}{10^{10}}$', '1')], '174997/2500000000'),
 (38, 4, 8, r'CASE: A roundabout has boundary $C_1: x^2+y^2=64$ and a circular pond $C_2: x^2+y^2=4$. (i) Represent $C_1$, $C_2$ in a diagram. (ii) Express y as a function of x for both. (iii)(a) Using integration find the area of region covered by the roundabout. <b>OR</b> (iii)(b) Using integration, find the area covered by the circular pond.', None, [
   (r'(i) Concentric circles, centre O, radii 8 and 2', '1'), (r'(ii) $C_1: y=\pm\sqrt{64-x^2}$; $C_2: y=\pm\sqrt{4-x^2}$', '1'),
   (r'(iii)(a) $4\int_0^8\sqrt{64-x^2}dx=2\left[x\sqrt{64-x^2}+64\sin^{-1}\tfrac x8\right]_0^8=64\pi$', '2'), (r'(iii)(b) $4\int_0^2\sqrt{4-x^2}dx=4\pi$', '2')], '64π · 4π'),
]
