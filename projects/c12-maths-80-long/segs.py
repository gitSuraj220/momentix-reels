# Maths 80/80 long video, voice segments (final script = Suraj's edit of the hook/pattern + his chat version after, no dates).
# (id, speaker, text). TTS-friendly: numbers as English words, maths spoken out.
# F = Anika (UbB19hYD8fvYxwJAVTY5), M = Suraj clone (pgRz5COLMSBlaG5Fezay).
SEGS = [
 ('m01', 'M', "Ye twenty twenty four ka board paper dekho, five marks ka question hai. Aur ye twenty twenty six ka. Equations dekho. "
             "x minus two y equals ten. Two x minus y minus z equals eight. Minus two y plus z equals seven. Bilkul same."),
 ('f01', 'F', "Sir, matlab CBSE bhi sawaal repeat karta hai?"),
 ('m02', 'M', "Karta hai. Aur sirf ye ek nahi. Maine twenty twenty three se twenty twenty six tak ke four board papers aur naya sample paper, paanchon analyze kiye. "
             "Aur unme seven sawaal aise mile jo paanchon papers mein aaye. Har paper mein lagbhag thirty marks, sirf in seven se. "
             "Aaj main batata hoon: paper kaise aata hai, kaunsa chapter kitne marks ka hai, wo seven sawaal, aur har chapter ke most important questions, taaki tum eighty out of eighty easily score kar pao. "
             "Aur end mein exam hall ke liye tips bhi. Toh skip mat karna."),
 ('m03', 'M', "Dekho, Maths ka paper hundred marks ka hota hai. Twenty internal assessment ke, aur eighty theory ke. Aur paper mein thirty eight sawaal aate hain, five sections mein. "
             "Section A: twenty sawaal, one one mark ke. Eighteen MCQ, aur aakhri two assertion reason. Total twenty. "
             "Section B: five sawaal, two two marks. Total ten. "
             "Section C: six sawaal, three three marks. Total eighteen. "
             "Section D: four lambe sawaal, five five marks. Total twenty. "
             "Aur Section E: three case study, four four marks. Total twelve. "
             "Twenty plus ten plus eighteen plus twenty plus twelve. Poore eighty."),
 ('m04', 'M', "Ab sabse kaam ki cheez. Kaunsa unit kitne marks ka hai. "
             "Relations aur Functions: eight. Algebra, yaani Matrices aur Determinants: ten. Calculus: thirty five. Vectors aur three D Geometry: fourteen. Linear Programming: five. Aur Probability: eight. "
             "Aur ye andaaza nahi hai. Twenty twenty five ka paper, twenty twenty six ka paper aur naya sample paper, teeno mein har unit ke marks bilkul yahi the."),
 ('f02', 'F', "Sir, Calculus akela thirty five?"),
 ('m05', 'M', "Haan. Eighty mein se thirty five, matlab paper ka lagbhag aadha. Aur Calculus mein five chapter hain: Continuity, Application of Derivatives, Integrals, Application of Integrals aur Differential Equations. "
             "Calculus kamzor hai, toh eighty out of eighty bhool jao. "
             "Ek baat aur. Chapter ke marks thode upar neeche hote hain, jaise Integrals ek saal five ka, agle saal eleven ka. Par unit ka total fix rehta hai. Isliye poore unit ko ek saath padho."),
 ('m06', 'M', "Ab wo cheez jo maine paanch papers milake nikali. Seven type ke sawaal, jo twenty twenty three, twenty twenty four, twenty twenty five, twenty twenty six aur sample paper, paanchon mein aaye. "
             "Pehla: matrix ka inverse nikaal ke system of equations solve karna. Paanchon mein. Aur jo abhi dekha, twenty twenty four aur twenty twenty six mein toh equations bhi same thi. "
             "Doosra: three D Geometry ka lamba sawaal. Line ka equation, point ka image, ya do lines ki distance. Paanchon mein, chaar baar five marks ka. "
             "Teesra: Application of Derivatives ki case study. Ya rate of change, ya maximum minimum. Paanchon mein. "
             "Chautha: integration se area nikalna. Paanchon mein. "
             "Paanchva: LPP, graph se solve karna. Paanchon mein, three marks ka. "
             "Chhatha: relation reflexive, symmetric, transitive hai ya nahi. Paanchon mein. "
             "Aur saatva: do bag wala probability, total probability aur Bayes. Twenty twenty four se har paper mein. "
             "In seven sawaalon ka total, har paper mein lagbhag thirty marks. Matlab ye seven pakke karo, toh thirty marks ki neev ready."),
 ('m07', 'M', "Aur ab ek surprise, jo end mein dena tha, abhi de deta hoon. "
             "Hamara Class twelve Maths Crash Course. Poore thirteen chapter. Har chapter ka formula sheet aur important questions. Last five saal ke PYQs, saal ke tag ke saath. "
             "Aur three poore papers solved: twenty twenty five, twenty twenty six aur sample paper, step marks ke saath, CBSE marking scheme ke hisaab se. "
             "Matlab jo hum ab chapter by chapter dekhne wale hain, wo sab ek jagah, revise karne ke liye ready. Link description aur pinned comment mein hai. "
             "Aur end tak rukna, exam hall ke tips abhi baaki hain."),
 ('m08', 'M', "Ab chalte hain har chapter pe. Important topics, aur wo sawaal jo baar baar aata hai."),
 ('m09', 'M', "Relations aur Functions, five marks. Reflexive, symmetric, transitive check karna, aur equivalence relation. Ye five papers mein se three mein five marks ka aaya. Saath mein one one, onto. "
             "Inverse Trigonometry, three marks. Principal value nikalna. Twenty twenty three, twenty twenty five aur twenty twenty six, teeno mein two marks ka. "
             "Trick: sin inverse ki range minus pi by two se pi by two. Cos inverse ki zero se pi. Answer is range ke bahar gaya, matlab galat hai."),
 ('m10', 'M', "Matrices aur Determinants, milake ten marks. Transpose, symmetric aur skew symmetric, ye MCQ mein aate hain. "
             "Par asli marks hain A inverse mein. Adjoint nikalo, determinant se divide karo, aur X equals A inverse B se system solve karo. Paanchon papers mein. "
             "Trick: A inverse nikalne ke baad A into A inverse check kar lo. Identity aaya, toh sahi. Thirty second lagte hain, five marks bachte hain."),
 ('m11', 'M', "Continuity aur Differentiability. Continuity check karna, implicit, parametric aur logarithmic differentiation, aur second derivative wala prove that. "
             "Repeat dekho: root one minus x square plus root one minus y square equals a into x minus y. Ye twenty twenty four mein three marks ka aaya, aur twenty twenty five mein five marks ka. "
             "Trick: is type mein x equals sin A aur y equals sin B rakh do. Sawaal three line mein khatam."),
 ('m12', 'M', "Application of Derivatives. Paper ka sabse bada chapter ban sakta hai, twenty twenty five mein fifteen marks. "
             "Important topics: rate of change, increasing decreasing, aur maxima minima. "
             "Repeat: case study. Twenty twenty three aur twenty twenty four mein rate of change, twenty twenty five, twenty twenty six aur sample paper mein maximum minimum. Har baar ek real situation: tank, camera, solar panel, delivery company. "
             "Trick: case study mein pehle function likho, phir derivative zero karo, phir second derivative se confirm. Three step, har step ke marks."),
 ('m13', 'M', "Integrals. Partial fractions, by parts, aur definite integral ki properties. "
             "Repeat: x square upon, x square plus a square, into x square plus b square. Twenty twenty four mein four aur nine ke saath, twenty twenty six mein nine aur sixteen ke saath. Same sawaal. "
             "Trick: x square ko t maan lo, sirf partial fraction ke liye. Two simple fractions ban jaate hain. "
             "Aur definite integral mein odd function, minus a se a tak, seedha zero. Ye MCQ mein free ka mark hai."),
 ('m14', 'M', "Application of Integrals. Ek hi kaam: integration se area. "
             "Paanchon papers mein. Parabola aur line, ellipse, circle, ya mod function. "
             "Trick: pehle graph banao aur area shade karo. Graph ke bhi marks hain, aur limits galat hone ka chance khatam."),
 ('m15', 'M', "Differential Equations. Order aur degree MCQ mein. Aur three marks ka particular solution: linear, homogeneous ya variable separable. "
             "Twenty twenty three, twenty twenty four, twenty twenty six aur sample paper, chaaron mein three marks ka. "
             "Trick: pehle pehchano kaunsa type hai. dy by dx plus P y equals Q dikha, toh integrating factor. Type sahi pehchana, toh aadha sawaal ho gaya."),
 ('m16', 'M', "Vectors. Two marks ke chhote sawaal: angle, projection, unit vector, parallelogram ka area. "
             "Repeat: parallelogram ke diagonals. Twenty twenty five aur twenty twenty six dono mein. "
             "Trick: sides di ho toh area equals a cross b ka modulus. Diagonals diye ho toh aadha, d one cross d two ka modulus. Ye half bhoolna mat."),
 ('m17', 'M', "Three D Geometry. Five marks ka pakka sawaal. "
             "Point ka image line mein: twenty twenty four aur twenty twenty five. Do lines parallel hain ya skew, aur unki distance: twenty twenty three aur twenty twenty six. "
             "Trick: image ke liye pehle foot of perpendicular nikalo. Wo point aur image ke beech ka midpoint hota hai. Bas."),
 ('m18', 'M', "Linear Programming. Five marks, aur sabse scoring. "
             "Graph se solve karna, paanchon papers mein three marks ka. "
             "Trick: corner points ki table banao, har point pe Z nikalo. Aur region unbounded hai, toh ek extra line likhna mat bhoolna."),
 ('m19', 'M', "Probability. Eight marks. "
             "Repeat: do bag ya do teen options wala sawaal, total probability aur Bayes. Turbulence, bank loan, smartwatch, har saal naya scene, sawaal same. "
             "Saath mein probability distribution aur mean: twenty twenty three, twenty twenty five aur twenty twenty six. "
             "Trick: tree diagram banao. Bayes ka formula ratta nahi, tree se direct dikh jaata hai."),
 ('m20', 'M', "Aur ab exam hall ke tips, jo free ke marks dilaate hain. "
             "Pehla: har step likho. Maths mein answer ke nahi, steps ke marks hain. Answer galat hua, phir bhi steps se aadhe marks. "
             "Doosra: OR wale sawaal mein dono padho, thirty second mein decide karo, phir badlo mat. "
             "Teesra: aakhri fifteen minute Section A ke liye rakho. Twenty MCQ aur assertion reason dobara check. Ek ek mark wahi bachata hai."),
 ('f03', 'F', "Sir, seven pakke sawaal, Calculus pe focus, aur har step likhna. Samajh gayi."),
 ('m21', 'M', "Bas. Is plan pe chalo, eighty out of eighty door nahi. Crash Course ka link description mein hai. Video kaam ka laga, toh share karo apne Maths wale doston ko. All the best."),
]
