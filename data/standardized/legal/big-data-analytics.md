---
source_file: big-data-analytics.pdf
doc_type: full_book
topic: book_review
copyright_note: local ingestion only; verify redistribution rights before publishing
---

         studies.       pattern.    data.    LEARNING OBJECTIVES 3 What is NoSQL?   3.1   What is  N o S QL? N ot  o nly  SQL     1.     2.   databases.

L E XER C I S E S      103     (30,minal)     (30,krishna)         (50,rahul)     (40,neha)         \033  A  \035 (a1:int,a2:int,a3:int,a4:int);     \033  dump A;     (12,2,3,4)     (2,4,5,65)     (2,4,5,65)     (23,44,3,2)     (23,44,3,2)     (1,2,3,4)     (4,3,2,1)     (5,6,7,8)     \033  B  \035     \033  dump B;     (23,4)     (1,3)     (2,7)     (5,3)     (1,4)     (6,4)     \033  C  \035     \033  dump C;     (1,{(1,2,3,4)},{(1,4),(1,3)})     (2,{(2,4,5,65),(2,4,5,65)},{(2,7)})     (5,{(5,6,7,8)},{(5,3)})     (23,{(23,44,3,2),(23,44,3,2)},{(23,4)})         that \037led.

230      CHAPTER 8/FREQUENT ITEMSET  MI N I NG the whole dataset is  s p ps  or 0.7 ps - - S , and set of items,  I I ) and not in  S X X X example. E xample 14 Consider the set of items  I   \037  { A, B, C, D, E S   \037  {{A}, { B }, { C   }, { D }, { AB }, { AC }, { BC }, { AD }, { CD }{ ABC   }} 1.   E } ,  { BD } ,  { }} . 2.   The set { E } is the only 1-itemset not contained in  S. 3.   { BD } is the only 2-itemset not in  S 4.   { S. \037nd that an itemset  X potential for a superset of  X - comes.  

  11.5   CLU S TERING OF SO C IAL  G RAPH S      289   2.   EB (4,5)  \036 e (4,5) or  e (4, 6)  \036  12/2  \036\033 1, 2, 3, 4  \036 \035  4  \036  10.}   3.   EB (4,6)  \036  10;  EB (5,7)  \036   EB (6, 7)  \036  6 and so on.  11.5.3   Girvan\037Newman Algorithm   1.     2.     3.     4.            N  in the graph   1.   N.   2.   N   3.   N  to all other nodes that use each edge.   4.  

170      CHAPTER 7/LINK  A NA L YSIS P Q R 1/2 1/2 1/2 1/2 P P Q R0 0 0 0 Q 0 R   7.3.4.1   Dealing with Dead Ends computed. E xample 2 1. 2. method. 3. 4.

104      CHAPTER 4/MAP R EDU C E     \033  Z  \035     \033  dump Z;     (1,{(4),(3)})     (2,{(7)})     (5,{(3)})     (23,{(4)})         \033  Z  \035     \033  dump Z;     (1,{(1,2)})     (2,{(2,4),(2,4)})     (5,{(5,6)})     (23,{(23,44),(23,44)})

290      CHAPTER 11/MINING SO C IAL  N ETWORK  G RAPH S   11.6   C ommunities in a  S ocial  G raph former de\037nes mutually  disjoint this text. {1,2,3,4,5,6,7,8,9} {1,2,3,4} {5,6,7,8,9} Remove (4,5 ) (4,6) Remove (4,5) {5,6,7,8} {9}  

  8.6   COUNT I NG FREQUENT ITEMS  I N A  S TREAM      231   the sample. S S of  S Let  T  be a subset of  S S - T T S  that is smaller than  T contradicting our selection of  T  as a subset of  S any such set. T   8.6 I tems in a  S -

  7.3 AGE R ANK      171 A B (a) A B (b) A B 1 ? 1 (1/2) of  1 B gets (1/2) A Value 1/2 (c ) A PR = 2/ 5 C PR = 2/ 7 B B gets (1/2) A Value B gets (1/3) C Value  PR = (1/2) * (2/5) + (1/3) * (2/7) = 31/105 (d)   7.3.4.2       ways:   1.       2.   \032   \034   \032 \034 , \034

38      o S QL?   3.     4.     5.     6.     7.     8.     9.     10.     11.   nothing concept). 3.1.1   Why NoSQL?   -     3.1.2   C  A P , also called as  ,    simultaneously:   1.     2.     3.   -   3.2 o S QL  B usiness Drivers

            LEARNING OBJECTIVES 5 Finding Similar Items   5.1  I     1.   -   2.     3.  

232      CHAPTER 8/FREQUENT ITEMSET  MI N I NG - - s  as a fraction of the baskets in which an itemset must appear in  8.6.1   can be used:    1.   iteration \037nishes.      2.   baskets has been collected.   

172      CHAPTER 7/LINK  A NA L YSIS \034   v   \031   \036   \034 Mv   \030  (1 \226  \034 \035 ) e / n M v e  all ones and  n E xample 3 \037 \036 .. 08 P Q R 1/2 1/2 1/2 1/2 P P Q R0 1 0 0 Q 0 R 1/2 1/2 1/2 1/2 P (0.8)* + (0.2)* = P Q R0 1 0 0 Q 0 R 1/3 1/3 1/3 1/3 P P Q R 1/3 1/3 1/3 1/3 Q 1/3 R 7/15 7/15 7/15 7/15 P P Q R 1/15 13/15 1/15 1/15 Q 1/15 R X X X P Q R \037 \036 \035 \035 \035 \034 \033 \032 \032 \032 \031 \037 \036 \035 \035 \035 \034 \033 \032 \032 \032 \037 \036 \035 \035 \035 \034 \033 \032 \032 \032 1 1 1 10 0 06 0 14 0 08 4 0 . . . . .6 60 15 6 0 776 0 536 1 688 73 3 53 3 21 33 . . . . / / / \037 \036 \035 \035 \035 \034 \033 \032 \032 \032 \037 \036 \035 \035 \035 \034 \033 \032 \032 \032 \036\036 \036 \037 \037 \036 \035 \035 \035 \034 \033 \032 \032 \032 7.3.5  

  3.2   N o S QL BU SI N ESS  D RI V ERS      39 \037ndings. - V olume V elocity Va ri ability Agility RDBMS   3.2.1   3.2.2  

  11.6   DIRE C T DI SC MM UNITIE S  IN A SO C IAL  G RAPH      291 11.6.1   - k k 7 3 1 8 6 25 4   A sample social graph. E xample 8 5, 6) and (4, 5, 6) and one 4-clique (2, 4, 5, 6).    k k  

106      CHAPTER 5/FINDING SIMILAR  I TEM S -   5.2 N eighbor  S ,   or  , is an optimiza - S  of points in a space  M q   \037   M , \037nd the set of closest  points in  S  to  q .

  8.6   COUNT I NG FREQUENT ITEMS  I N A  S TREAM      233 s , then this set can    1.   -     2.     8.6.2   c  and  giving the   i   th   \016   c ) i   e   \016 ci \016   c ) 0 ,   - c items to 1.  

  7.4 FFI C P AGE R ANK      173 - - is listed   \037rst.   7.4 C omputation of Page R ank M   7.4.1   -   - -

  5.2 EARE S T  N EIGHBOR SEAR C H      107 5.2.1   . q q   \036  {X i , i  \036  1, ..., n}.   ), nn  in X, that is D(X nn , q)  \035  D(X i , q), i  \036  1, ..., n \224 of sets. 5.2.2   s ( A, B A  and  B

234      CHAPTER 8/FREQUENT ITEMSET  MI N I NG an itemset  I - tion is that if  I E xample 15 I c e   \0361/2 I I  appears,  I  appears, each of  its doubleton subsets will commence scoring, since each of the immediate\ subsets of those double - k th time  I k k I |, at which  I     S ummary      - many baskets.         items is the number of baskets containing  itemsets.         I , then it is likely to contain another par - ticular item  j j   is also in a basket containing  I  is called the  contain  j .         - - - -        could use a two-dimensional array to count 

174      CHAPTER 7/LINK  A NA L YSIS M 5  =  Source node sO ut de gree Dest in atio n node s 12 3,  5 21 1 31 5 43 2, 3,  5 52 2,  4 01 00 0 00 0 1/3 1/2 1/2 00 1/3 0 00 00 1/2 1/2 01 1/3 0   7.4.2   PageRank Implementation Using Map Reduce v   \031   \036   \034 Mv   \030  (1 \226  \034 ) e   / n \034 n  is the number of nodes and  e v v   \031 v ,  v \031  and  M    v \031 \037   v  and matrix  M on disk    v   \036  [1/ N ] N    \037   M  and  v  and update  v \031 \037   v \031  to disk as  v  for next iteration \037   v  \226  v \031 A lgorithm

40      o S QL? 3.2.3   3.2.4   Agility - \037 1.   24  \036 without having to take the database of\036ine.   2.     3.   Schema-less data model: 

292      CHAPTER 11/MINING SO C IAL  N ETWORK  G RAPH S k k  \035 1) members  G k C     All  k G   G C G C k  \035 1 com -     Connected components in  G C     Each connected component in  G C     C  be the set of communities formed for  G . A lgorithm E xample 9  a :(1, 2, 3);  b :(1, 2, 8);  c :(2, 4, 5);  d :(2, 4, 6);  e :(2, 5, 6);  f :(4, 5, 6) k  \036 Clique  a  and clique  b G C   Connected components in  G C a, b ) and ( c, d, e, f   1.   c 1 : (1, 2, 3, 8)   2.   c 2 : (2, 4, 5, 6) Thus the community set  C   \036  { c 1,  c

     235 i ,  j ,  c c is the count of the pair { i ,  j   } and  i   \022   j . An  to \037nd the triple for ( i ,  j         An  - -        justi\037es our ignoring other pairs.      The PCY algorithm: space that is not needed to count the items.  the number of times a pair has hashed to  the \037rst pass.         The multistage and multihash algorithm:   \037rst and second pass of the PCY algorithm  buckets in all hash tables.         random sample of the baskets, small enough  - quent in the whole but not the sample).         The SON algorithm: - -      - -

  11.6   DIRE C T DI SC MM UNITIE S  IN A SO C IAL  G RAPH      293 e d b a f c   11.6.2   k k  - ing  k is the ratio of the number of edges within a community to the total numb\er of all edges connected to  - density metric.

108      CHAPTER 5/FINDING SIMILAR  I TEM S   1.   A  and  B   2.     3.     4.   Consider two sets  A   \036  {0, 1, 2, 4, 6} and  B   \036 A  and  B .   JS AB AB AB (, ) || || \037 \036 \035 \034   JS AB (, ) {, } {, ,, ,, ,, } . \037\037 \037 02 01 23 5 679 2 8 02 5 \034 A A A A A B A   \033   B A B A   \032   B E xample 1   {, ,, ,} ,{ ,, }, {, ,, } 12 34 51 67 24 68 \034 J J J ({ ,, ,, }, {, ,} ) ({ ,, ,, }, {, ,, }) ({ , 12 34 51 67 1 7 12 34 52 46 8 2 7 16 \037 \037 , , }, {, ,, }) 72 46 8 1 6 \037

  7.4 FFI C P AGE R ANK      175 v old (v)  and matrix  M  on disk v   \031   \036  (1  \226   \034 \035 )/ N i d i ): i ,  d i ,  dest 1 , \205, dest di ,  v old (i) j   \036  1, \205,  d i v new ( dest j )  \030   \036   \034   v old ( i   )/ d i A lgorithm    \037   \033    \037   p Np  of its  d p ) ( v ( P   )) to the destination pages of its out-edges    \037   p d   \031 (   p ) ( v \031 (   p ))    \037   \037 A lgorithm v   M v The  i   th i    th -   multiplication.

  3.2   N o S QL BU SI N ESS  D RI V ERS      41 write operations.   4.     in    databases since  database.   5.          :      :      :      Storage Site Preprocessing Hadoop Ke y\037v alue storage Onlin e quer y engine Activity data  

236      CHAPTER 8/FREQUENT ITEMSET  MI N I NG         E   1.     i  is in basket  j  if and only if  i  divides  j   \026  con\037dence.   2.      s  is 10,000.    999999.    N       M  pairs that occur exactly  once.  M  of these pairs consist of two  M           for counting candidate pairs (a triangular  array count[ i ][ j ] that holds an integer count  i   \022 \037rst case neglect the space needed to translate  neglect the space needed for the hash table.      As a function of  N  and  M , what is the mini - this data?   3.   and  n count is in a [100]?   4.   I - set of  B contains exactly  K  items. As a function of  I ,  B , and  K : (a)   per array element?    (b)   What is the largest possible number of    (c)   less space than the triangular array?   

176      CHAPTER 7/LINK  A NA L YSIS 7.4.3   an intermediate combiner comes for the fact that for  v   \031 i , the  i   th v , at the  Let us say that the  M  matrix and  v v M - pute  v   \031 M v v   \031 v M v   \031 v   \031   k 2 k k   \036  3. v 1 \037 v 2 \037 v 3 \037 v 1 v 2 v 3 M 11 M 12 M 13 M 21 M 22 M 23 M 31 M 32 M 33 =   k 2 M M ij v ,  v j v j  has to be sent to  k M ij i v k v j   th  stripe of  v  and the  i   th   stripe of  v   \031 M ij   M   7.5 opic- S ensitive Page R ank - -

  5.3 PPLI C S  O F   N EARE S T  N EIGHBOR SEAR C H      109 E xample 2 Consider two customers  C 1 and  C     C 1 \037 \036\035 Pen, Bread, Belt ,C hocolate \034   C 2 \037 \036\035 Chocolat e, Prin te r, Belt , Pen, Paper, Juice, Frui t \034   JS CC (, ) { { 12 \037 Pen, Belt, Chocolate} Pen, Bread, Belt, Chocol a t te , Printer, Paper, Juice, Fruit} \034   \037\037 3 8 0 375 . \034   5.3 pplications of  N N eighbor  S the common applications:   1.     k -   2.     systems  CBIR system  

294      CHAPTER 11/MINING SO C IAL  N ETWORK  G RAPH S   11.7  S im R ank 11.7.1   SimRank Implementation - N N .  X A  or  C  or  P A X 1 again  or  P P X C X 1,  X P X X 2 rather than  X X 1 and  X X X A C X X 2 

E XER CI SES      237   5.   - of baskets is large enough that each item - - in 1/1000 of the baskets. Let  s  be the sup - s   the second pass.   6.   - tion used distributes the pairs to buckets in  is in each bucket, and the 4950 big\036big pairs  (a)   As a function of  s , the ratio of the sup - - (b)   As a function of  s be counted on the second pass?   7.   {1,2,3} {2,3,4} {3,4,5} {4,5,6} {1,3,5} {2,4,6}  {1,3,4} {2,4,5} {3,5,6} {1,2,4} {2,3,5} {3,4,6}.  table with 10 buckets, and the set { i, j } is  hashed to bucket  i   \021   j  mod 10. (a)   for each item and each pair of items. (b)   Which pairs hash to which buckets? (c)     (d)   pass of the PCY algorithm?   8.   hash pairs to nine buckets, using the hash  i   \020   j the set of candidate pairs?   9.   the set { i, j } is hashed to bucket 2 i   \020  3 j   \020  4  i   \020  4 j not symmetric in  i  and  j that  i   \022   j - - - -   10.   - quent itemsets: {A,B}, {A,C}, {A,D}, {B,C}, 

42      o S QL?   6.   Analytics and business intelligence:  -   3.3 o S QL  C ase  S tudies - 3.3.1   Amazon DynamoDB \036 - (   Ke y\037v alue store Car t data E-commerce Final order RDBMS Session data Ke y\037 va lue store  

oSÂâÜ5õ±±IéFqÓOÑ÷òîÐ:®p¹Ãâ Û4®§·Ê%p. ºàMMÒQd8¼àûÇÃ5¦ëçU§wx»ÅJMCÞh¥oÃØumW×4»þ>µÙ]rïg!Íy=W¢Í¦£gxK0I\³PÀùcÙ­ðÆ×vÜ¤{ïUÃêaXæ_ÏY©¥¤hÀÀÂò¾Û[S0%eg/°W	#
wø~V³¼@hSÜG@*$úk¥ã®W""/`ÉYç³½@S·>-Â×zß5ýZ»ÍU<7QXp3ÀÜ­QÐ\$hÆE¼Ûhk0î«¯â¯¤4.òÉ=Ë!³m°]AÕwf²9Û5n¶ñ<Í xÜ¸oÆÍÓJÜ,°TûË#-åÏ±Cs[Gp¯úd¯mÎI©¤5lèB³ÊºÆ÷'/>{

  7.5 OPI C - S ENSITIVE  P AGE R ANK      177 topic, is computed. -   computed.    k \037   K  \036  number of topics \037 \027   to transition to one of the pages of that topic k    q  is issued, \037   q  ( \030  its context) to each of the topics \037 q   A lgorithm

  11.8   COUNTING  T RIANGLE S  IN A SO C IAL  G RAPH      295   11.8 ounting  T riangles in a  S ocial  G raph homophily \224 which is the tendency of individuals to  associate and     and \223 A  is associated (friend) to  B  and  B  is associated with  C , then  A  and  C  will also become associates (friends).  - X3 X2 X1 B C A P2 P1    

238      CHAPTER 8/FREQUENT ITEMSET  MI N I NG     A ssignments   1.   (a)   (b)   PCY Algorithm (c)   (d)   SON Algorithm (e)      R   1.   216.      2.   -     3.   et al - bases     4.       5.       6.   -

178      CHAPTER 7/LINK  A NA L YSIS     pages. 7.5.2   \223   the steady-state distribution of medicines pages is boosted. S e s S  and 0 in  S v   \031\036   \034 M v   \030  (1 \226  \034 \035 ) e s   /| S   | M S S  which indicates those pages    1.   two steps:     (a)     (b)

    understand my busy schedule and patiently waited             my writing for the last two months. 

110      CHAPTER 5/FINDING SIMILAR  I TEM S   3.   - - this basis.   4.       5.4 imilarity of Documents   best?, etc. -   this    1.     2.     3.   patent grant.

  3.3   N o S QL C ASE   ST UD IES      43   1.   Scalable:    2.     3.     4.     5.     6.     7.   -   8.     9.     10.   \035   11.   3.3.2     -

      traditional clustering techniques.    Learn and understand the CURE Algorithm  for big data.    LEARNING OBJECTIVES 9   9.1  I or objects. of  n  objects,  \037nd  K similarity  alike  but the  -

296      CHAPTER 11/MINING SO C IAL  N ETWORK  G RAPH S 11.8.1   clustering coef\037cient  - A  associated with  B  and  C  implies  B  and  C - 11.8.2   u ;  v u, v take O( n 3 n in addition to its high computation cost is that it takes the same amoun\t of time to identify that a graph  does not possess a triangle as it takes to \037nd triangles.  x, y check if ( z x  and  y  in the graph.  0 2 de gr ee vV v \037 \036 \035 \034 - } six times (once each as { }, { x, z, y }, { z }, { }, { z, x, y } and { }). - n m m

  5.4   SIMILARITY O F   D O C UMENT S      111   4.     5.     5.4.1   Plagiarism Detection - - may still contain 50 \031 - 5.4.1.1   databases, academic journals and publications, 200 \030 \030 5.4.1.2   iThenticate - make up the similarity index.   1.     2.     3.  

  7.6   LINK  S      179   2.       (a) (b)   ) that is 75 \026 \026 for  this user? \026 time and Computer pages 25 \026 S  with   -   7.6   Link  S pam \026  which means about 20 \026 link   spam.

44      o S QL? 3.3.3   MongoDB the same way but has the option of indexing an embedded \037eld. 3.3.4   Neo4j - -    and an  end node -

180      CHAPTER 7/LINK  A NA L YSIS 7.6.1   pages:   1.   pointing to these inaccessible pages.   2.       example,  could be placed in such accessible pages.   3.   Own pages       1.  

    Importance of Big Data Analytics     What is New in Analytics? - - - - -

240      CHAPTER 9/CLUSTERING  A PPROA C HES - the challenge of clustering high-dimensional data.   9.2   Overview of  C lustering  T echniques dimensional data. 9.2.1   Basic Concepts - m n m n  columns, one for each attribute. xi  and  xj  as  d ( xi, xj   1.   dx xd xx dx xx xx S ik ij ik ij k (, )( ,) (, ), , \037\036\035 \034   2.   dx xx xx xS ik ij ij (, ), \037\036 \037\035 \034 0

112      CHAPTER 5/FINDING SIMILAR  I TEM S 5.4.2   Document Clustering     -     a  - 5.4.3   although not identical.   5.5 ollaborative Filtering as a  S S   - tion of this magnitude is a signi\037cant challenge. -

  11.8   COUNTING  T RIANGLE S  IN A SO C IAL  G RAPH      297 m m  edges.   1.   m ).   2.     3.     4.   m m 3/2 this implementation is only O( m 3/2 ).   1.   Consider each edge ( v 1 ,  v 2 v 1  and  v 2   2.   v 1 v 1 v 2 - tices adjacent to  v 1  and call them  u 1 ,  u 2  , \205,  u k ,  k  will be less than  m u   3.   u i   u i ,  v 2 ) exists and if  v 1 u i - ted because of the \037rst hash table with key being edges.  v 1  is O( m m  edges, the total time  spent counting other triangles is O( m 3/2 ). 11.8.3   the \037ner details of the MR implementation.  Let  G V  of a  G  as 1, 2, ...,  n   E  on ( V  \032  V   E ( A, B A  and  B A   \034   B .

  7.6   LINK  S      181   2.   expenses, etc.   3.   - - of pages. Inaccessibl e pages Accessibl e page sO wn page s Target (T) 1 2 M Th ousands of farm page s     1.     2.     3.  

viii      -     Intent of the Book -    

  3.4   N o S QL D   AR C HITE C T U RA L  N S      45   3.4 o S QL Data  A 3.4.1     1.     2.     3.     4.   3.4.1.1   A   \035     1.     2.     3.   key N ).   4.     1.   Distinct keys   2.   :   -

  5.5   S  A SIMILAR-SET S   P ROBLEM      113 Buys Simila r Ma y also  bu y   5.5.1 Online Retail   1.     millions of distinct catalog items.   2.       3.     4.  

  9.2 T E C HNIQUES      241 distance. E xample 1 1.       2.     Think of a space with one dimension for each customer     A book is a point in this space ( x 1 ,  x 2 ,\205,  x k x i   \037  1 iff the  i    th  customer bought the CD   3.   E xample 2 1. x 1 ,  x 2 ,\205,  x k x i   \037  1 iff the  i    th appears in the document 2.   3.         :      :  

298      CHAPTER 11/MINING SO C IAL  N ETWORK  G RAPH S E EX YE XZ EY Z (, )( ,) (, ) \037\036 \037\036 E A ,  B  and  C  can be generated only when  X   \034   Y   \034   Z because if  A   \034   B   \034   C , then  X  can only be  A ,  Y  is  B  and  Z  is  C .  E E ( u, v u, v ) be a tuple of the join  term  E ( X ,  Y u  and  v  to get the bucket numbers for  X  and  Y bucket to which  Z b b 3 E ( u, v )  h ( u ),  h ( v ),  z h ( x )  h ( u ),  y ,  h ( v )) for any  y x ,  h ( u ),  h ( v )) for any  x .  b m  tuples of the  E mb b 3   O( m/b 2   O(( m/b 2 ) 3/2  or O( m 3/2 / b 3 b 3 m 3/2 ).  -    S ummary           - - ing to objects   links   -      -      that says nodes and edges of the graph tend  to cluster in communities.

     ix       1.     -   2.   Chapter 2   .   3.   Chapter 3   .   4.     5.     6.   Chapter 6     7.   -   8.  

46      o S QL?   the cloud.   3.4.1.2     2008.   \034 \033  is  \034 \033 Cassandra. Cassandra has a multi-dimensional data  -

182      CHAPTER 7/LINK  A NA L YSIS \034 n m a single target  t . x y t m  sup - t  points to the  m  pages and  m  pages point to  t  to get  y y y    xm y mn xy m n \037\036 \036 \035 \034 \033 \032 \031 \030 \027 \037\036 \036\035 \026 \026 \026 \026\026 \026 1 (1 2 ) \037 \037 y mn \036 \035 \034 \033 \032 \031 \030 \027 1 m t y  as y x c m n \037 \036 \035 \034 \033 \032 \031 \030 \027 1 2 \026 \035\035\035 c \037 \036 \036 \037 \035 \034\034 \034 \034 \034 (1 ) 11 2 \034   \036  0.08, then 1 1 28 2 \037 \036 \035 . and   c \037 \036 \037 1 1 04 4 \035 . \035 \026  and also 44 \026  of  the fraction  m/n m   7.6.2   -

114      CHAPTER 5/FINDING SIMILAR  I TEM S  and  . Both styles depend on the concept of a similarity func - \031  

242      CHAPTER 9/CLUSTERING  A PPROA C HES 9.2.2   Clustering Applications   1.   -     2.   -     3.   - clustering purposes.      4.       5.       6.   -     7.     8.   -

E XER C I S E S      299      like: \036   Collaboration  graphs display interactions which can  setting. \036     These  \036     - \036   :  A  - -      -      suf\037cient for community detection.       - one popular community detection algo - rithm based on this concept.      k of communities.      - - -      - using an algorithm that uses O( m 3/2    E   1.   - a social graph.   2.   factor and \037nd all communities. EA B F CD

x      -   9.     -   10.   Chapter 10   -   11.   Chapter 11   -   12.   Analytics.     13.   - gramming assignments that can be used to demonstrate the concepts discus\sed in the chapters.    14.       Audience

  7.7 UBS AND  A UTHORITIES      183 patterns is infeasible. Another practical class of methods to track and detect spam would be to \make some modi\037cations    1.       \036   2.   r t r \036 t )/ r index.   7.7   Hubs and  A uthorities    

  3.4   N o S QL D   AR C HITE C T U RA L  N S      47 pincode: 400058 }, cost: 50000 }   1.     2.     3.     4.     5.   Column f amily:   Tw eets Te xt He y there! User_ID 123 User_ID 456 Date 2015-09-30:3:45 Date 2015-09-30:3:29 Te xt Gooood! 1232e3-32b2-32de 12342e23b32-77fd Column name Ke y Column  va lu e  

ÊdMÅmïnwðÎê\üqÄù§ó/Ë$c,H urÍåÜ·nþ¤öaðL'ëIlÁ®o+»æöÍaÃõK}wÉH|"Iz ¼eiÀz¦7}¼O~­®cHâOÚò|ÕOP­AAAAäxLÿ "ûù¿­t9ò¿ßCõ.TA^Ôÿ º³øCõ¥r?v¦þú	4A·i~ï[²µ ÿÐÀ exòÊ V4/'æâ­T=eweæR®í ¤¾#ï¡Wµá$ügÍµawÜ°NÐ¯XàcËIúW«íµqÜÔ±$Æz/h

  9.2 T E C HNIQUES      243 9.2.3   Clustering Strategies -   1.   - two sub-clusters.   2.   K  is the  K K to identify in the dataset.    K  clusters, and like -   1.   - bute at a time (monothetic) to compute the distance?   2.     3.     1.   -

Acknowledgements - - idea of this book in the \036rst place. 

184      CHAPTER 7/LINK  A NA L YSIS 7.7.1   authorities \224.   \223 hubs Hu b Hu b Hu b A uthor it y pag e Au thor ity page   E xample 4 E xample 5 tutorial sites like \223 \224,   \223 \224,   \223 form hub pages.

  5.6 E C B A S ED ON  US ER  R S      115   5.6 ecommendation  B ased on User  R atings - - has a \223   users  and  items utility matrix ,  n n -stars. Then,  n  times in the intersection if  n  is the minimum of the number of  times it appears in B and in C. Ann Bob Carl Doug HP1 4 55 3 4 1 45 3 HP2 HP3 SW1 SW2 SW3  

244      CHAPTER 9/CLUSTERING  A PPROA C HES -     2.     9.2.4   Curse of Dimensionality higher dimensions. - - dif\037cult. li m (max mi n) mi n di st di st di st  as   \037 \036\035 \034 0 d

300      CHAPTER 11/MINING SO C IAL  N ETWORK  G RAPH S   3.     4.     5.       A ssignments   1.     2.   -   3.   on the same dataset to \037nd communities.   4.      R   1.         M.    -   ,   1(2):   135\226159.   2.   , 435:814.   3.     4.   .   5.   - tions.  ICDM   6.   et al.   - .   7.   -   8.   -   9.   et al . (2005).  .   10.   - - .    11.   , 486:75\226174.

About the Authors Analytics. 

48      o S QL? 3.4.1.3   - - tions of all documents. \032 - hyperlinks, etc. \036  7. 

  7.7 UBS AND  A UTHORITIES      185 7.7.2     1.     2.     3.   subgraphs of  good  hubs and  good -   7.7.2.1   Steps of the HITS Algorithm (When Submitted with a Query q) q q :   1.   q S  be the set of top  n S \035 n  is about 200.)   2.   S  into a large set  T  (base set):    S .    S   3.   T   4.   T  using sub-graph  SG ( V ,  E ) .  p , let     (a)   a ( p p     (b)   h ( p p     (c)   ( p ,  q E p  to  q

¯ò¥Ôç6×ÉEþOc¾JVUU>­0ÛRfn¾®îêË2
ß

$F÷VÉj%'Î¯:ÐT:$ µ¬kÈqµè²¾°4úD ¬>zÎ

  9.3 IERAR C HI C      245   9.3   C lustering - larity; ease of handling of any forms of similarity or distance; can be \extended to be applicable with any  - 9.3.1     1.     2.  

116      CHAPTER 5/FINDING SIMILAR  I TEM S E xample 3 } and { a and  b \031 quite good. - u  and Cluster  c u Cluster  c  that  u u u  and  c Ann Bob Carl Doug HP 4 4.67 33 4.5 1 SW     5.7   -

  3.4   N o S QL D   AR C HITE C T U RA L  N S      49 3.4.1.4   - \035 ,  \035 -   \032 - -   -   1.     2.    

Appendix   1.       2.     366K   users for a total of   2.9M   social edges.   3.   -   4.   set.     5.   -   6.   -   7.       (a)       (b)       (c)  

186      CHAPTER 7/LINK  A NA L YSIS   5.      a ( p p .    h ( p p .     p p q 1 q 2 q 3 q 1 q 2 q 3     6.   operations I and O.    Let  A  be the adjacency matrix of SG:  A ( p ,  q ) is 1 if  p  has a link to  q    Let  A T  be the transpose of  A . S T  

246      CHAPTER 9/CLUSTERING  A PPROA C HES Agglomerati ve Step  0 Step  0 Divisiv e a b c d e d  e a  b c d  e a b c d  e Step  1 Step  1 Step  2 Step  2 Step  3 Step  3 Step  4 Step  4     1.   -   2.   Complete-link clustering:      3.     4.   - ter is called its  merging (or splitting) the clusters when   1.   K K  clusters.

50      o S QL?   3.   need to integrate with public datasets.   1.     2.     3.     4.     5.     6.     7.     8.     3.5 ariations of  N o S QL  A - -

  5.7 I S C E  M EA S URE S      117 section. 5.7.1   De\037nition of a Distance Metric   1.     2.     3.   d numbers such that:   1.   d ( x, y )  \027     0. ( )   2.   d ( x, y )  \036  0 iff  x  \036    ( )   3.   d ( x, y )  \036  d ( ) .    ( )   4.   d ( x, y )   \026  d ( x, z )  \030  d ( z, y ).   ( ) x  to  y z . ||x|| ||y|| ||x+y|| < ||x|| +  ||y|| ||x+y|| = ||x|| +  ||y|| ||x+y||  ||y|| ||x||  

Contents   vii   xi Chapter 1     1   1   1.1     1 1.1.1     1   1.2     2 1.2.1     2   1.3     3   1.4     4 1.4.1     4 1.4.2     5 1.4.3     5   1.5     6   1.6     7 1.6.1     7 1.6.2     7   8   8 Chapter 2     11   11   2.1     11

  3.6   U SI o S QL  T O M A N A G E  B I G D      51   3.6   Using  N o S QL to Manage  B ig Data 3.6.1   What is a Big Data NoSQL Solution? -   subsections. 3.6.1.1   Recommendation   -   3.6.1.2   - 3.6.1.3   Real-Time Data Handling

  7.7 UBS AND  A UTHORITIES      187    Let  h i i  iterations.    Let  a i i  iterations.    a i   \036   A T  h i \2261    h i   \036   Aa i    a i   \036   A T Aa i \0361 ,  h i   \036   AA T h i \2261 a i   \036  ( A T A ) i a 0 ,  h i   \036  ( AA T ) h 0   7.   - \035 ap ap aq qV () () [( )] \037 \036 \035 2 \035 \035 hp hp hq qV () () [( )] \037 \036 \035 2 \035   8.     9.     10.   1.   q S. 2.   S  into the base set  T . 3.   SG ( V ,  E ) using  T . 4.   a ( p )  \036   h ( p )  \036  1 for all  p  in  V . 5.   p  in  V       a ( p ) and  h ( p ); } 6.   A lgorithm

  9.3 IERAR C HI C      247 o (0, 0) x (1, 1) o x (4.7, 1.3) Dendrogra m Data: o ...  data point x ...  centroid o (4, 1) x (4.5, 0.5) o (5, 0) (5, 3) o (2, 1) o (1, 2) x (1.5, 1.5)     2.     3.     4.     1.   O ( m m 

302      APPENDIX     (d)   http://datacite.org     (e)         http://linkeddata.org     (g)       (h)       (i)       (j)   http://quandl.com     (k)   http://enigma.io     (l)  

188      CHAPTER 7/LINK  A NA L YSIS E xample 6 q 1 q 2 q 3 p 1 p 2   1 st   I operation:      a ( q 1 )  \036  1,  a ( q 2 )  \036   a ( q 3 )  \036  0,  a ( p 1 )  \036  3,  a ( p 2 )  \036  2   O operation:      h ( q 1 )  \036  5,  h ( q 2 )  \036  3,  h ( q 3 )  \036  5,  h ( p 1 )  \036  1,  h ( p 2 )  \036  0      a ( q 1 )  \036  0.267,  a ( q 2 )  \036   a ( q 3 )  \036  0,  a ( p 1 )  \036  0.802,  a ( p 2 )  \036  0.535      h ( q 1 )  \036  0.645,  h ( q 2 )  \036  0.387,  h ( q 3 )  \036  0.645,  h ( p 1 )  \036  0.129,  h ( p 2 )  \036  0      a ( q 1 )  \036  0.061,  a ( q 2 )  \036   a ( q 3 )  \036  0,  a ( p 1 )  \036  0.791,  a ( p 2 )  \036  0.609      h ( q 1 )  \036  0.656,  h ( q 2 )  \036  0.371,  h ( q 3 )  \036  0.656,  h ( p 1 )  \036  0.029,  h ( p 2 )  \036  0      a ( q 1 )  \036   a ( q 2 )  \036   a ( q 3 )  \036  0,  a ( p 1 )  \036  0.788,  a ( p 2 )  \036  0.615      h ( q 1 )  \036  0.657,  h ( q 2 )  \036  0.369,  h ( q 3 )  \036  0.657,  h ( p 1 )  \036   h ( p 2 )  \036  0

52      o S QL? 3.6.1.4   Content Management 3.6.1.5   Catalog Management data model. 3.6.1.6   -   3.6.1.7   Mobile Applications mobile users spend only 20 \031 \031 competitors. 3.6.1.8   Internet of Things - and systems.

118      CHAPTER 5/FINDING SIMILAR  I TEM S 5.7.2   Euclidean Distances x, y x 1 ,  y 1 ) and ( x 2 ,  y 2 ). The  || || xx yy 12 12 \037\036 \037   n -dimensional  n Lr - stant  r Lr d     dx xx yy yx y nn ii r r i n ([ ,, ..., ], [, , ..., ]) () / 12 12 1 1 \037\036 \037 \035 \034 .   L 1 L 2 -norm, is de\037ned as dx xx yy yx y nn ii i n ([ ,, ..., ], [, , ..., ]) () 12 12 2 1 \037\036 \037 \035 x i  \036  y i ) 2   \036  ( y i  \036  x i ) 2 5 y  = (9, 8) 4 3 x  = (5, 5) L 2 -nor m: dist( x ,  y ) =    4 2  +  3 2  =  5 L 1 -nor m: dist( x ,  y ) = 4 + 3 =  7 L \037 -nor m: dist( x ,  y ) = max {3, 4} =  4

xiv      CONTENTS   2.2     11 2.2.1     12 2.2.2     12 2.2.3     13   2.3     13 2.3.1     14 2.3.2     14 2.3.3     16 2.3.4     18   2.4     18 2.4.1     19 2.4.2     19 2.4.3     20 2.4.4     20 2.4.5   Sqoop   20 2.4.6     20 2.4.7     20 2.4.8     21   2.5     21   2.6     23 2.6.1     23 2.6.2     24 2.6.3     24 2.6.4     24 2.6.5     24   24   25   25 Chapter 3     37   37   3.1     37 3.1.1     38 3.1.2     38

248      CHAPTER 9/CLUSTERING  A PPROA C HES huge I/O costs.   2.     9.3.2     5  E xample 3 - -   1.     2.     3.     9.4   Partitioning Methods  K  is the  K  K -

     189   algorithm  and the  - S Q )  -    S ummary    is called Link Analysis.    and susceptible to spam attacks.    for the purpose of appearing high up in        on Link Analysis to combat term spam and     on terms appearing on that page, but some       random, to one of the pages to which their 

CONTENTS      xv   3.2     38 3.2.1     39 3.2.2     39 3.2.3     40 3.2.4     40   3.3     42 3.3.1     42 3.3.2     43 3.3.3     44 3.3.4     44   3.4     45 3.4.1     45   3.5     50   3.6     51 3.6.1     51 3.6.2     53 3.6.3     54 3.6.4     54 3.6.5     55   58   58   59 Chapter 4     69   69   4.1     69 4.1.1     70 4.1.2     71   4.2     75 4.2.1     76 4.2.2     76 4.2.3     76 4.2.4   Combiners   76 4.2.5     78 4.2.6     80

  3.6   U SI o S QL  T O M A N A G E  B I G D      53 3.6.1.9   Fraud Detection - mechanism. 3.6.2   - -  

  5.7 I S C E  M EA S URE S      119 L \025 -norm, which is the limit as  r the  Lr r L \025 x i  \226  y i i E xample 4 x 1 ,  x 2 ,  x 3 ,  x 4 4 2 0 24 x 3 x 1 x 2 x 2 x 3 x 4 x 1 1 3 2 4 2 5 0 5 x 4 Data point s Data matr ix P oint Attr ib ute1 Attr ib ute2 0 5 3 6 0 6 1 3.6 1 0 2.2 4 4.2 4 0 5.1 1 0 0 5.39 0 0 7 x 2 x 2 x 3 x 3 x 4 x 4 x 1 x 1 x 2 x 2 x 3 x 3 x 4 x 4 x 1 x 1 Manhattan distance Euclidean distance

190      CHAPTER 7/LINK  A NA L YSIS          dead ends and spider traps.    storing the transition matrix and the        Link spam can be formally stated as a class of        .      The solution to these equations is essentially 

  9.4      249 algorithm is used. The simplest and most popular algorithm in this class is the  K K -means called the BFR algorithm. 9.4.1   K-Means Algorithm The  K K K - - K -means algorithm is  S  (data points),  K  (number of clusters) K   clusters 1.   Choose initial  K 2.    while  termination condition is not satis\037ed  do    (a)      (b)     end while A lgorithm

54      o S QL? 3.6.3   , and  -   - 3.6.4   Choosing Distribution Models   1.   -   2.      \035 :   -    -

A ad-hoc queries, 133 application, 18 38, 41, 53 authorities, 183 automated storage scaling, 43 B bags, 20 big data applications for text based  case study of big data solutions, 7\2268 de\037ned, 1 blocks, 71 built-in fault tolerance, 43 C C++, 23 catalog management, 52 291\226292 cloaking, 160\226161 cloud computing, 2 cluster computing, 70 clustering of social graphs, 285\226290 (CURE) algorithm, 254\226258 collaboration graphs, 284 266\226269 columnar databases, 4 combiners, 176 communities in a social graph,  290\226294 concept drift, 130 concise sampling, 137\226138 consistent hashing, 55\22656 269\226275 content management, 52 continuous queries, 132 CouchDB, 48 D data extracted, transformed and loaded  Index

E XER C ISES      191    E   1.   \035\035 D C EF G B A (a)    for all nodes. (b)   (c)   - tation  \034   \036  0.8.   2.   \035\035 A D B C E F G   3.   Let the adjacency matrix for a graph of four  n 1  to  n 4 \035\035 A \037 \036 \035 \034 \034 \034 \034 \033 \032 \031 \031 \031 \031 01 11 00 11 10 01 00 01     k   \036  6, and identify the best authority and  hub nodes.   4.     5.   x  for the next iteration of the    algorithm: \035\035 x \037 \036 \035 \034 \034 \034 \034 \034 \034 \034 \033 \032 \031 \031 \031 \031 \031 \031 \031 31 2 43 8 69 3 34 1 18 8 45 3 . . . . . .   6.      A  \033  B, C    B  \033  A, D, E, F    C  \033  A, F     page  m  at iteration 0 is  PR ( m )  \036  1 and tele - \034   \036 -

xvi      CONTENTS   4.3     81 4.3.1     82 4.3.2     83 4.3.3     83 4.3.4     84 4.3.5     85 4.3.6     87 4.3.7     88 4.3.8     89 4.3.9     90   91   92   92 Chapter 5     105   105   5.1     105   5.2     106 5.2.1     107 5.2.2     107   5.3     109   5.4     110 5.4.1     111 5.4.2     112 5.4.3     112   5.5     112 5.5.1     113   5.6     115   5.7     116 5.7.1     117 5.7.2     118 5.7.3     120 5.7.4   Cosine Distance   120 5.7.5     122 5.7.6     122

250      CHAPTER 9/CLUSTERING  A PPROA C HES Arbitrar ily par tition objects into K  groups Loop if needed Update the cluster centroids Update the cluster centroids Reassign objects The initial dataset K  =  2   K -means. The  K K  cluster- T  iterations of  the  K m N is O ( T  \036  K  \036  m  \036  N K -means  - K K - K - K K clusters objects with numeric and categorical attributes in a way simila\r to the  K

  3.6   U SI o S QL  T O M A N A G E  B I G D      55 Cassandra has a peer-to-peer model. 3.6.5   3.6.5.1   Manage Data Better by Moving Queries to the Data -   3.6.5.2   Using Consistent Hashing Data on a Cluster n modulo  s    

120      CHAPTER 5/FINDING SIMILAR  I TEM S 5.7.3   The  -   dA BJ AB AB AB AB J (, )( ,) \037\036 \037 \035\036 \034 \035 1 \034   1.     2.     3.   axiom.   4.   5.7.4   Cosine Distance - L 2 of  x  and  y and D2.   1.     2.  

CONTENTS      xvii   123   124   125   125 Chapter 6     127   127   6.1     127 \037 6.2     128 6.2.1     128   6.3     130 \037 6.4     131 6.4.1     131 6.4.2     131 6.4.3     132 6.4.4     132 \037 6.5     132 \037 6.6     133 6.6.1     133 6.6.2     134 6.6.3     134 6.6.4     135 6.6.5     135 \037 6.7     136 6.7.1     136 6.7.2     137 6.7.3     137   6.8     138 6.8.1     139 6.8.2     140 6.8.3     141 \037 6.9     143 6.9.1     143 6.9.2     143 6.9.3     145 6.9.4     146

304      INDEX database management system  (DBMS), 5, 127 data mining algorithms, 3 algorithm, 147\226152 applications, 128, 131\226132 counting distinct elements in,  143\226146 \037ltering, 138\226142 \037nancial applications, 132 131\226132 sampling in, 135\226138 synopsis or sketch of data, 135 133\226134 dead ends, 168, 170 DELETE statement, 40 disjoint communities, 290 distributed \037le systems (DFS), 70\22671 document clustering, 112 document path, 48 E extracted, transformed and loaded  F 143\226146 fraud detection, 53 204\226211 G H assumptions, 13 components, 13\22618 de\037ned, 11\22612 limitations, 23\22624 potential stability issues, 24 security concerns, 23 small data and, 24 (HDFS), 13, 19, 39, 41, 71 \037le system, 23 non-POSIX operations, 23 storing of \037les, 23 (HDFS), 6 hashing, 55\22656 HCatalog, 19\22620 hubs, 183 I information linkage graphs, 284 iThenticate, 111 J 120 23 1.6, 14 job scheduling and monitoring, 18 format, 20, 44, 48 K keyspace, 46, 48

192      CHAPTER 7/LINK  A NA L YSIS     A ssignments   1.   input will normally be in the form of sparse  (a)   (b)   -     2.   transition matrix. List the top-10 pages as    3.   - -   4.     5.      R   1.   (2008).  .   \035\035 A B C F E D   7.   \033  2, 3  \033  2, 2  \033  1, 2  \033 - - (a)   \034   \036  0 (b)   \034   \036  0.5 (c)   \034   \036  1   8.   taxation factor of 0.8.     a b c   9.     -   10.  

56      o S QL?   i ,  j  and  k A l  and  m B i  and  j C i i (i) (ii) j j k l m m l A k C Ser ve rs :  A,  B,   C Object:  i, j, k, l,  m B B A   Consistent hashing. 3.6.5.3   Using Replication to Scale Reads  

  5.7 I S C E  M EA S URE S      121   3.   x  and  y  is the same as the  y  and  x .   4.   - x  to  y z  and then to  y x  to  y . 1.0 0.8 0.6 0.4 0.2 0.2 0.4 0.6 0.8 1.0 D 1  = (0.8, 0.3) D 2  = (0.2, 0.7) Q  = (0.4, 0.8) cos  a 1  = 0.74 cos  a 2  = 0.98   E xample 5   D 1   \036  (5, 0, 3, 0, 2, 0, 0, 2, 0, 0)   D 2   \036   (3, 0, 2, 0, 1, 1, 0, 1, 0, 1) D 1 \024 D 2  \036  5 * 3  \030 \034 0 * 0  \030 \034 3 * 2  \030 \034 0 * 0  \030 \034 2 * 1  \030 \034 0 * 1  \030 \034 0 * 1  \030 \034 2 * 1  \030 \034 0 * 0  \030 \034 0 * 1  \036  25 || D 1||  \036  (5 * 5  \030 \034 0 * 0  \030 \034 3 * 3  \030 \034 0 * 0  \030 \034 2 * 2  \030 \034 0 * 0  \030 \034 0 * 0  \030 \034 2 * 2  \030 \034 0 * 0  \030 \034 0 * 0)0.5  \036  (42)0.5  \036  6.481 || D 2||  \036  (3 * 3  \030 \034 0 * 0  \030 \034 2 * 2  \030 \034 0 * 0  \030 \034 1 * 1  \030 \034 1 * 1  \030 \034 0 * 0  \030 \034 1 * 1  \030 \034 0 * 0  \030 \034 1 * 1)0.5  \036 \034 (17)0.5  \036  4.12 cos( D 1,  D 2 )  \036  0.94 The angle  \023

  9.4      251 K - K K K K , the  number of clusters. 9.4.2   K -means that is designed to deal with datasets so large that they  n - n   \035   1.   N   2.   i , the sum of the  i    th i .   3.   i i    th denoted as SUMSQ   i . -   1.   The  i th  SU M i N .   2.   i th  dimension is  SUMS Q     SU M ii NN \037 \036 \035 \034 \033 \032 \031 2 .   3.   i th  k

INDEX      305 examples, 46 K-means algorithm, 249\226254 L Linux, 23 literals, 200 L -norm, 119 L1-norm, 118 L2-norm, 118 Lr norm, 118\226119 M counting, 206\226210 handling larger datasets, 215\226224 algorithms using, 81\22691 combiners, 76\22677 distributed cache, 80 distributed \037le systems (DFS), 70\22671 HDFS and, 17 intersection operation, 85\22686 map tasks, 76 matrix multiplication of large  matrices, 89\22690 natural join, computing, 87\22688 physical organization of compute  nodes, 71\22675 (SON) Algorithm and, 228 ling of failed tasks, 78 selections, computing, 83\22684 union operation, 85 metadata information, 71 migration of data, 3\2264 mobile computing, 2 modern day transaction analysis, 41 N 106\226110 analytics and business intelligence, 42 case studies, 42\22644 catalog management, 52 companies using, 37 consistent hashing data on a  content management, 52 dealing with online queries, 39 distribution models, 54\22655 distribution of queries to  41 fraud detection, 53 handling and managing big data,  51\22657 mobile applications, 52 modern day transaction analysis  in, 41 40\22641 speed, 41 storage models, 41 50 O one-time queries, 132  

xviii      CONTENTS \037 6.10     146 6.10.1     147 6.10.2     147 6.10.3     149 6.10.4     151 \037 6.11     152 6.11.1     152 6.11.2     153   155   156   157   158 Chapter 7   Link Analysis   159   159   7.1     159   7.2     160   7.3     162 7.3.1     163 7.3.2     164 7.3.3     167 7.3.4     169 7.3.5     172   7.4     173 7.4.1     173 7.4.2     174 7.4.3     176   7.5     176 7.5.1     177 7.5.2     178 7.5.3     178   7.6     179 7.6.1     180 7.6.2     182

252      CHAPTER 9/CLUSTERING  A PPROA C HES k of objects:   1.     2.     3.   A cluster .  Its points are in the DS . Compressed sets . Their points are in  the CS . The centroi d Po ints in the RS  

R EFEREN C ES      193   2.   D.   -   kleinber/   3.   -   4.   1999.   5.   - , 2002.   6.   .   7.    Com -

122      CHAPTER 5/FINDING SIMILAR  I TEM S 5.7.5   Edit Distance x  \036  x 1  x 2  \205 x n   and   y  \036  y 1   y 2  \205 y m x   to  y y x - x  and  y x  and  y x y x  and  y :   dx yx yx y (, )( ,) \037\036 \035 2L CS \034   1.   x  into string  y   2.     3.   x  to  y  or  y  to  x  is the same.   4.   x  to  z  plus  z  to  y  will always be  x y . E xample 6 Let  x  \036  abcde  and  y  \036 x  into  y a u  and  v  after  d .    distance   \036   3 . x , y )  \036   bcde xy xy \037\036 \035\037 \036\035 25 62 43 LC S( ,) * 5.7.6   Hamming Distance

  3.6   U SI o S QL  T O M A N A G E  B I G D      57 3.6.5.4   Letting the Database Distribute Queries Evenly to DataNodes 3.6.5.5   - - { \223Eno\224:1, \223Ename\224:\223Alia\224, \223Job\224:\223Manager\224, \223Dno\224:   \22320\224, \223Dname\224:   \223Account\224, \223Loc\224:\223Mumbai\224 } Json Eno 1 Alia Manager 20 2 = Neeta Analyst 10 + 10 Sales Delhi 20 Accounts Mumbai 30 Finance Pune 3K r ishna President 30 Ename Job Dno Dno Loc Dname  

CONTENTS      xix   7.7     183 7.7.1     184 7.7.2     185   189   191   192   192 Chapter 8     195   195   8.1     195   8.2     196 8.2.1     196 8.2.2     197 8.2.3     199   8.3     204 8.3.1     204 8.3.2     206 8.3.3     208 8.3.4     210 8.3.5     211   8.4     215 8.4.1     216 8.4.2     221 8.4.3     223   8.5     224 8.5.1     224 8.5.2     226 8.5.3     228 8.5.4     229   8.6     231 8.6.1     232 8.6.2     233   234

  1.     2.     3.     4.   The triangle inequality is also satis\037ed because if  x  is the number of component in which  p  and  r y  is the number of component in which  r  and  q p  and  q  cannot differ in  x   \030   y  components. E xample 7 p 1   \036  10101;  p 2   \036 d ( p 1 ,  p 2 )  \036  2 E xample 8 x   \036  010101001;  y   \036 \036 x  and  y . S      123    S ummary    applications, including textual similarity of  documents and similarity of buying habits of  customers.    a function on pairs of points in a space that  The distance is symmetric; it does not matter     in an  n

   them.    algorithms.    insuf\037cient to handle larger datasets.          itemset mining methods. LEARNING OBJECTIVES 8   8.1  I -   many of the same baskets.   Chapter   -

  9.4      253 9.4.2.1   K   1.   x i,  x 2,\205,  xn N X j i X j 2 i   2.   N point.   3.     4.     5.   9.4.2.2   How to Decide Whether a Point is near a Cluster or Not? - deviations in any dimension. Thus, the \037rst thing to do with a point  p p p \034 distance of  p p \034

306      INDEX (OCR), 109 P computation, 164\226166, 173\226176 dealing with dead ends, 170 de\037nition, 163\226164 modi\037ed, 169\226172 matrices, 173 216\226221 personal computers (PCs), data storage  plagiarism detection, 111 R 224\226226 RDF data model, 4 commonly seen, 265 content-based, 269\226275 model, 266 (RDBMS), 5, 38\22639, 55 Riak, 46 S (SON) Algorithm, 226\226228 scalability of big data, 5, 43 71\22673 SELECT statement, 40 similarity of big data, 110\226111 of documents, 110\226112 user ratings and, 115 singleton, 138 social graphs counting triangles in, 295\226298 spam, 160\226162 spam mass, 183 spammers, 160 speed of data, 4 spider traps, 168, 171\226172 (SCC), 167 synopsis or sketch of data, 135 T tendrils, 167 Thrift, 19 176\226179 traditional data management, 4 transaction log analysis, 132 tubes, 167 U user-de\037ned functions (UDFs), 19 user ratings, 115 V W who-talks-to-whom graphs, 284 X XML data model, 4, 20 Y Z znodes, 21

xx      CONTENTS   236   238   238 Chapter 9     239   239   9.1     239   9.2     240 9.2.1     240 9.2.2     242 9.2.3     243 9.2.4     244   9.3     245 9.3.1     245 9.3.2     248   9.4     248 9.4.1     249 9.4.2     251   9.5   The CURE Algorithm   254 9.5.1     255 9.5.2     255   9.6     258 9.6.1     259 9.6.2     259 9.6.3     261   261   262   264   264 Chapter 10     265   265   10.1     265 10.1.1     265

58      o S QL?    S ummary                      based on the data loads.    queries.               eview Questions   1.     2.     3.     4.     5.   -   6.     7.     8.   - tural patterns?   9.     10.     11.     12.     13.     14.  

124      CHAPTER 5/FINDING SIMILAR  I TEM S sometimes called the  L 2 -norm, is the  dimension. Another distance suitable for  or the  L 1 -norm, is the sum of the magnitudes  dimension.          to a space of strings, and is the number of  can also be computed as the sum of the  of the longest common subsequence of the  strings.       E   1.     2.   -   3.   pairs of set: (a)   {1, 2, 3, 4} and {2, 3, 5, 7} (b)   {3, 2, 1} and {2, 4, 6} (c)   {1, 2, 3, 4} and {5, 6, 7, 8}   4.   x y ,  (a)   x   \036  (1 1 0 0 0),  y   \036  (0 0 0 1 1) (b)   x   \036  (0 1 0 1 1),  y   \036  (1 0 1 0 0) (c)   x   \036  (0 1 2 4 5 3),  y   \036  (5 6 7 9 10 8)   5.     6.   (a)   x   \036  0101010001 and  y   \036  0100011000 (b)   x   \036  111111100 and  y   \036  000111111   7.   - - - -   8.   pair of strings:

254      CHAPTER 9/CLUSTERING  A PPROA C HES E xample 4 p p  in a cluster with cen - p  is SQRT () () () 51 0 1 10 20 2 15 5 10 22 2 \037 \036 \035 \034 \033 \032 \031 \030 \037 \036 \035 \034 \033 \032 \031 \030 \037 \036 \035 \034 \033 \032 \031 \027 \026 \025 \024 \025 \023 \022 \025 \021 \021 \025 \020 71 4 . p or not to include  p - i th   i i -   9.5 he  C U RE   A lgorithm the name of the algorithm.

196      CHAPTER 8/FREQUENT ITEMSET  MI N I NG -   8.2   Market- B asket Model   - I  \037  { i 1 , \205,  i k }  be a set of  k  elements, called items. Let  B   \037  { b 1 , \205,  b n } be a set of  n  subsets of  I b i   \036   I   I  other hand, in a document basket application, the set  I that document. 8.2.1   Let  I  \037  { i 1 , \205,  i k } be a set of items. Let  D T  is a set of items such that  T  \035   I

RE F EREN C E S      125 (a)   (b)   (c)     9.   - -     A ssignments   1.   n- - (a)   (b)     2.   -    R   1.   Commons, http://dx.doi.org/10.7916/D83   776PG.   2.     3.   \223   Computing,   4.     -   [doi \027 10.1561/1100000009].   5.   - - - 2002.   6.     7.   - -   8.   -

L A BO O R Y  E X ER C ISES      59     Laboratory  E I.     1.       (a)         (b)         (c)     $ sudoaddusermusersudo     (d)     $ sumuser   2.         3.   using the command       4.     database:     $ sudo apt-get update   5.       $ sudo apt-get install -y mongodb-org   6.   - additional information.     must  

CONTENTS      xxi 10.1.2     265 10.1.3     265   10.2     266   10.3     266 10.3.1     266 10.3.2     267 10.3.3     268   10.4     269 10.4.1     269 10.4.2     271 10.4.3     272 10.4.4     273 10.4.5     274   275   276   276 Chapter 11     279   279   11.1     279   11.2     280   11.3     280 11.3.1     281 11.3.2     281   11.4     284   11.5     285 11.5.1     286 11.5.2     288 11.5.3     289   11.6     290 11.6.1     291 11.6.2     293   11.7     294 11.7.1     294

  8.2 M ODEL      197 A  be a set of items. A transaction  T  is said to contain  A A   \035   T. k  items is a  k I I to  s E xample 1 \037  {milk (m), coke (c), pepsi (p), beer (b), juice (j)}    s   \037  3 1.   T1  \037  {m, c, b} 2.   T2  \037 3.   T3  \037  {m, b} 4.   T4  \037  {c, j} 5.   T5  \037 6.   T6  \037 7.   T7  \037 8.   T8  \037 8.2.2   Applications -

126      CHAPTER 5/FINDING SIMILAR  I TEM S   9.   -   10.   -     11.     89\03694.

  9.5 HE C URE   A LGORITH M      255 9.5.1   Overview of the Algorithm - k  k - d n \034  sampled data points into  p  p  9.5.2   CURE Implementation 9.5.2.1 Initialization Step the best with CURE. - - \033 \033 points).   

60      o S QL?   7.         8.     command:       9.       ------------ II.   (a)     $ mongo   O/P:     connecting to: test     (b)     O/P:     (c)   DB methods:   calls                                

198      CHAPTER 8/FREQUENT ITEMSET  MI N I NG E xample 2   1.   - 2.       - lots of customers buy them. E xample 3 - - -

      applications.    able to identify the issues and challenges a     sampling techniques.    potential applications.       LEARNING OBJECTIVES 6   6.1  I - sient    -

xxii      CONTENTS   11.8     295 11.8.1     296 11.8.2     296 11.8.3     297   298   299   300   300   301   303

256      CHAPTER 9/CLUSTERING  A PPROA C HES - 9.5.2.2   Completion Phase \037nal clusters:   1.   - \037ciently close clusters.   2.   p assign  p p . Salar y e e e e e e e e e e e h h h hh h h Age h h h h hh  

L A BO O R Y  E X ER C ISES      61                     -                                 \034 \033 ) 0 \032 off 1 \032 \032 all   \034 write concern doc \033  ) \035 sets the write concern for writes to the db   \034 write concern doc \033  ) \035 unsets the write concern for writes to the db             (d)     O/P:

  8.2 M ODEL      199 - ers who bought that item. 1. 2.   1.   - mendations.   2.     3.   - -   4.   -   5.   Chemical and biological analysis: 8.2.3   Association Rule Mining I  \034\033 j I  

200      CHAPTER 8/FREQUENT ITEMSET  MI N I NG and  j I  appear in  some basket, then  j A     Let  I  \037  { I 1 ,  I 2 , \205,  I m } be a set of  m  distinct attributes, also called  . Let  D T set  I  . An   is an implication of the form  X   \032   Y X ,  Y  \035   I X   \031   Y  \037   \030 .  X  is called antecedent and  Y  consequent. X \032 Y X   \027   Y X   \027   Y s. - \037dence  c. Let  X   \034   Y - Con\037dence ( X  \034   Y    ) : \037   P ( Y    |    X   )  \037 X   \027   Y    X    ) X  and  Y . Con\037dence  E xample 4 1.   B 1   \037  { m, c, b } 2.   B 2   \037  { m, p, j } 3.   B 3   \037  { m, b } 4.   B 4   \037  { c, j } 5.   B 5   \037  { } 6.   B 6   \037  { } 7.   B 7   \037  { } 8.   B 8   \037  { }

62      o S QL?   {                         },     }   \033   1.     2.   them.   3.     4.     5.     6.   \037 1.     2.     3.     4.  

      of big data.    Learn why traditional data storage cannot        LEARNING OBJECTIVES 1 Big Data Analytics   1.1 B ig Data 12   15 1.1.1   So What is Big Data? 18   21 \037  of these   

128      MS the  continuous queries  interact with it at the time of our choice.  \037 6.2   Data  S S ystems   6.2.1   -   1.     2.     3.  

  8.2 M ODEL      201 m ,  b }  \034  c has Support Freque nc y \037\037 \037 {, ,} .% mb c 3 8 37 5 Conf id ence Support Support \037\037 \037 {, ,} {, } % mb c mb 3 5 60 A  \032   B  A  and  A   \027   B . A ,  B  and  A   \027   B A  \032   B  and  B  \032   A  and check whether    1.   min sup .   2.   E xample 5 Consider a small database with four items  I   \037 I \026  and 60 \026 \026 \026 .  - \026 \032 \032 is less than 60 \026 .   i T2 ( Continued   )

  9.5 HE C URE   A LGORITH M      257 Salar y e e e e e e e e e e e h h h hh h h Age h h h h Pi ck  (sa y)  4 remote points fo r each cluster . hh   Salar y e e e e e e e e e e e h h h hh h h Age h Mo ve  points (sa y) 20% t ow ard the centroid. h h h h h  

  6.2   M  MANAGE M ENT SY S TE MS      129   4.     5.     6.   must be possible.    1.     2.     3.     Metadata storage Working storage Summary storage Stream input regulator Input stream Query processor Query repository User queries Output stream  

L A BO O R Y  E X ER C ISES      63 tag_list(id,post_id,tag)     {   _id: POST_ID         description: POST_DESCRIPTION,                     comments: [   {                 like: LIKES   },   {                 like: LIKES   }    ]     } RDBMS Collection Column

202      CHAPTER 8/FREQUENT ITEMSET  MI N I NG T3 T4   50 \026 Large 100 \026 Large 50 \026 Large 25 \026 50 \026 Large 25 \026 0 \026 50 \026 Large 25 \026 25 \026 25 \026 0 \026 0 \026 25 \026 0 \026   \025   \037  60% \032 100 \026 \032 50 \026 No \032 50 \026 No \032 100 \026   (Continued)

  

  8.2 M ODEL      203 - - E xample 6 No No 50 350 400 100 500 600 S   \024   C Then Support   ( SC \037\036 \036 )% 500 1000 50 \033\033\033\033 Conf id ence  ( SC \037\036 \036 )% 500 600 83 Ex pe ct ed  confidence  () SC \037\036 \035 \036 350 500 1000 85% \037 350/400  \037\033 87.5 \026

130      MS   6.3   Data  S   ,   and  -   - Both  these lead to a phenomenon called  Concept   drift input    Thus,  Concept drift - online  mining of changes \224 and \223 -

64      o S QL?   1.   The use command:  -             \034 \033 -         db             admin (empty)     local 0.078GB     test (empty)     atleast one document into it.         admin   (empty)     local   0.078GB         test    (empty)   2.   existing database.             delete the default test database.         admin (empty)     local 0.078GB         test (empty)

  6.4 XA M PLE S M   A PPLI C S      131 The   \037 6.4 xamples of Data  S A pplications many such examples.  6.4.1   Sensor Networks     1.     2.   6.4.2     1.  

204      CHAPTER 8/FREQUENT ITEMSET  MI N I NG - X  \024   Y X Y X Y  or that  X - Y . Li ft Conf id en ce Support Support Support () () () () () XY XY Y XY X \037\036 \037 \036 \035 \034 \034 Support () Y A lift smaller than 1 indicates that  X  and  Y X Y  or that  X   with  Y. X Y X Y  or that  X  and  Y   8.3 I temsets when the algorithm is used for big data. 8.3.1   (: ,, ..., ) Bi d item item item n 12

258      CHAPTER 9/CLUSTERING  A PPROA C HES p     9.6 lustering  S -   1.     2.   -   3.   - tering techniques.

TàÏuU½aT[ÁZa@A´B2uÈ6´Iî;ºx;D×^éOù/i¥ì½qºõuOÍeÜ¿5~³ú£­mhÙÛR¶·§tiEBH¥Ñá¦þix¾+Ær×É¤õÿ ïÞö /:ÔÕZm[U°ã¼Ü©`ã CæÇ½ø·Þý%éÕ,>sãmÄÛQÒ±ÙP

132      MS   2.   6.4.3   Financial Applications   - typical queries:   1.     2.   \036  and also with    6.4.4     1.     2.     potential  frauds.  \037 6.5   1.     2.  

L A BO O R Y  E X ER C ISES      65                       admin (empty)     local 0.078GB     test (empty)   3.               capped Boolean Boolean number collection.  also. number in the capped collection.

  1.3      3 Big data (in penta by tes) User cli ck  stream RFID Sensor W eb logs Off er histor y W eb (in terab ytes) CRM (in gegab ytes ) ERP (in megab ytes) Tr ansactions Operations Customer segmentation Suppor t Dynamic pr icing Mobil eW eb Beh av io r   and .   1.3 ypes of  B ig Data - -

  6.6 UE S M P RO C E SS ING      133 and  ad-hoc  queries - \037 6.6 ssues in Data  S 6.6.1  

  8.3 LGOR I THM  F OR F I ND I NG FREQUENT ITEMSETS      205 BID, item Bask et Bask et Item Item Item Item Item Item Item Item Item Item Item Item Etc. Bask et  

134      MS without accessing disk. 6.6.2     - - et al. 6.6.3   Sliding Windows           n n , or it can be all  t come in. E xample 1  WHERE S.type  \035

66      o S QL?      use test1     switched to db test1     \033             \033                 \033         \033         students       4.   database.                     \033         students             \033         -Again check the list of collection:     \033     students         \033

äÍÉìA.d
a	ÿÈ°ôÙlã§ôTBJÍgÄf~QÛ´xÀ0kcv@­¶Æ´BØ tÐ
¡üA+0V­: V A+âTIDâþÄMõÃÑúAÀ ÃU¥ÝvàvÆf/IÄÑã­8ZÞÿGÞ§å­xÞHÂ[	Ô¼5Ð	-oÄQ­É¼Ê\"2nãEÒuwóþ=G Â°7ðÒqµ%ÙÛìÉOsÚ¸¸ØÚØí4ðÒØmãì2.2ä°Äw1dNþþ-7²ù"OÁDÇ¤zøÛ¶È{L}<í~gChø×Lþõ!ôdÛxO!ic ^9¹¦OD¬é+#Õwó:ê©ýfPÙí­½3ý×¸DÜ­÷LºÖèu¶%s¬9©`¦&³d¨2_fþ µõBJ­ÇhÖ°xr¸[R¤êúy~.µ®Cmè\ªÿ5Xì6Aí^Ð÷½ï:§ð;M	Ûü§»Âò:õ^}®¬YÑVII5²¢ær^I-ì.-VôqúþbzuqQ]OqQ}×RÄÜ 67Èl7ÚfÌû¿ÆÖûQ£cèÍ6÷ØÝ~ ÎÄãIsÊ$9a\Î3®a70ÛØÆìãÅì>ãåìãõ¼Ý&;x;Mðv\ám}¿iôsþ  åûb~W8CùIþÊM² %vwÚ1hó&¢ë2E}ù4õ»Þ';~%"k=	÷2¿èçxÃ7ÔuëÑçJ?OÏe¥rÎxÔù"ä·Îù$Ýök&¿ôi zÕPÇ©UÔ/Ä
Ïoø wÔ®K>Ú¼áè|Ä£Ízxdª.ÌÖûg<×lçëL§ÃOÜ´ÿC7¿Æs¼DèåGRº¸	V÷If¯^Éoô<PO=#¨¡Vy>÷/§¿ñ.¡ÑÈÌ	· Òzq` hoF¡s´G2åeæ©,þR¨³f´Ødûó<{û®Z×¨æ}ÑÞgCý	§C ^9¹¦OD¬é+#Õwó:ê©ýfPÙí­½3ý×¸DÜ­÷LºÖèu¶%s¬9©`¦&³d¨2_fþ µõBJ­ÇhÖ°xr¸[R¤êúy~.µ®Cmè\ªÿ5Xì6Aí^Ð÷½ï:§ð;M	Ûü§»Âò:õ^}®¬YÑVII5²¢ær^I-ì.-VôqúþbzuqQ]OqQ}×RÄÜ 67Èl7ÚfÌû¿ÆÖûQ£cèÍ6÷ØÝ~ ÎÄãIsÊ$9a\Î3®a70ÛØÆìãÅì>ãåìãõ¼Ý&;x;Mðv\ám}¿iôsþ  åûb~W8CùIþÊM² %vwÚ1hó&¢ë2E}ù4õ»Þ';~%"k=	÷2¿èçxÃ7ÔuëÑçJ?OÏe¥rÎxÔù"ä·Îù$Ýök&¿ôi zÕPÇ©UÔ/Ä
Ïoø wÔ®K>Ú¼áè|Ä£Ízxdª.ÌÖûg<×lçëL§ÃOÜ´ÿC7¿Æs¼DèåGRº¸	V÷If¯^Éoô<PO=#¨¡Vy>÷/§¿ñ.¡ÑÈÌ	· Òzq` hoF¡s´G2åeæ©,þR¨³f´Ødûó<{û®Z×¨æ}ÑÞgCý	§C

  6.6 UE S M P RO C E SS ING      135 E xample 2  WHERE S.customer id  \035 \035   6.6.4     - synopsis  or  sketch  of the  to a minimum. 6.6.5   Blocking Operators A 

  9.6   CLUSTERING  S TREA M S      259   Clustering. 9.6.1   K -medians ( K D  is divided into chunks  D 1 , \205,  D r , ..., each of which contains at  most  m   m N m  points,  for any  mN . \037 K m K  clusters. - of the selected clusters. 9.6.2   - mance guarantees in the worst case but is quite complex and out of the s\cope of this book.   1.       2.   -  

L A BO O R Y  E X ER C ISES      67   5.                          elements.      Arrays:      or added.                a speci\037c symbol type.                     Code:           RDBMS  { \034 key \033 : \034 \033 } \032   Less Than { \034 key \033 :{$lt: \034 \033 }} \034 50 ( Continued   )

4      A C S - - - - complex, etc.   1.4 raditional  V ersus  B ig Data  A   experience.    the combined effects of all these systems. 1.4.1   - traditional systems.

136      MS   \037 6.7 ampling in Data  S 6.7.1   Reservoir Sampling ef\037ciently N  \226 1),  N of the data that is not possible. N n

206      CHAPTER 8/FREQUENT ITEMSET  MI N I NG E xample 7 {23, 45, 11001} {13, 48, 92, 145, 222} {\205 - - k 25 2 300 \037 \036 \035 \034 \033 \032 \031 \030 \027 \026 \025 \024 \023  pairs of items in the  nk k /!  time to gen - k  for a basket with  n k - k n k 8.3.2   Itemset Counting using Main Memory -

68      o S QL? RDBMS  Less Than  { \034 key \033 :{$lte: \034 \033 }} \034\032  50 { \034 key \033 :{$gt: \034 \033 }} \033 50 { \034 key \033 :{$gte: \034 \033 }} \033\032  50 { \034 key \033 :{$ne: \034 \033 }} \032  50

  6.7   SA M MS      137 n n   t   \034 n /( t   \034 i i ,  and keeping the  i after seeing  n n k k  inde - k one with the  i i ). 6.7.2   Biased Reservoir Sampling - 6.7.3   Concise Sampling - of  distinct  of distinct customer ids is de\036nitely much smaller than \223 n

  1.4 RA D A PPROA C H      5 1.4.2   - the platforms. 1.4.3   Advantage of \223Big Data\224 Analytics     1.     2.     1.   Scalability \226 nodes can be added to scale the system with little admi\nistration.   2.     3.     4.     5.  

260      CHAPTER 9/CLUSTERING  A PPROA C HES   3.   N ) buckets.   1.     2.   N .   3.   9.6.2.1   Initializing Buckets p p p K then (assuming  K   \032   p K  clusters. - pute the other needed parameters for merging clusters ahead. 9.6.2.2     1.   N   2.   p   1.       2.   buckets.      3.  

  8.3 LGOR I THM  F OR F I ND I NG FREQUENT ITEMSETS      207 these counts. - k k -itemset. Let  n \023\033 k   \023\033 n n k n kn k \037 \036 \035 \034 \033 \032 \031 \030 ! !( )! E xample 8 n nn () / \037 12 pairs.  This algorithm will   fail if (#items) 2 5 items is   10 10 1 2 51 0 55 9 () * \037 \036 \033 10 2 n 2 n  \023   2 15 n   \022  33,000.  k- k   \024\033 only concentrate on algorithms for counting pairs.

138      MS   1.   The sample is maintained as a set  S  of  \033 \032  pairs.    2.   singleton .    3.   n .   4.   \031 \031   5.   \031 .   6.   S   7.     8.     9.   \031 \037 \030 , and apply this      10.   \031 / \031 \037 \030   11.   \031 \037 \030 ). \031 \037 \030  may be chosen to be about 10 \036 \031 of  \031 -   6.8   Filtering  S

6      A C S   1.     2.     3.     4.     5.     1.5 echnologies  A vailable for  B ig Data       - -   model.

SU MM      261 E xample 5 The simplest case is using a  K k pick  pk \037 , or  pk \037  and cluster the  p  points into  k  k  clusters of the \037rst bucket and the  k  clusters of the second; the matching that mini - 9.6.3   Answering Queries m m   \031   N m   m 2 m selected buckets. m m  and  m   \035 k k  clusters.    S ummary    Clustering: the   

208      CHAPTER 8/FREQUENT ITEMSET  MI N I NG 8.3.3     n   n   is the number of distinct items. - the number of distinct items seen so far) and enter the item and its co\de into the table. 8.3.3.1   i, j pair so that  i   \022   j A [ i ,  j ] in a two-dimensional (2-D) array  A .   1.   {1, 2}, {1, 3},\205, {1,  n }, {2, 3}, {2, 4},\205,{2,  n }, \205 { n  \036 2,  n  \036 1}, { n  \036 2,  n }, { n  \036 1,  n }   2.   i ,  j } is at position   () (/ ) in ij \037\037 \036\037 12 1 1,2 1, 31 ,4 1,5 2, 32 ,4 2,5 3,4 3,5 4,5 Pa ir  { i ,  j } is at position  ( i  \226 1) ( n  \226  i  / 2) +  j  \226  i  { 1,2}: 0 + 2 \226 1 =  1  {1,3} = 0 + 3 \226 1 =  2   {1,4} = 0 + 4 \226 1 =  3  {1,5} = 0 + 5 \226 1 = 4   { 2,3} = (2 \226 1) * (5 \226 2/2) + 3 \226 2 =  5  {2,4} = (2 \226 1) * (5 \226 2/2) + 4 \226 2 = 6   { 2,5} = (2 \226 1) * (5 \226 2/2) + 5 \226 2 =  7  {3,4} = (3 \226 1) * (5 \226 3/2) + 4 \226 2 = 8   {3,5} =  9  {4,5} = 10 Pai r 1,2 1,3 1,4 1,5 2,3 2,4 2, 5 3, 4 3,5 4,5 Positio n 1 2 3 4 5 6 7 8 9 10  

  6.8 MS      139 -   6.8.1   An Example function \223 h   exact fraction of bits set to 1 will be slightly less than 1/8th, becaus\e it is possible that two URLs could 

  1.6   CASE  S TU D S OLUTIONS      7   1.6 ase  S tudy of  B ig Data  S olutions   1.   -   2.     3.   -   4.       5.   1.6.1   Case Study 1   1.6.2   Case Study 2 1.6.2.1  

70      CHAPTER 4/MAP R EDU C E MapReduce Client JobT racke r Master Sla ve s DataNode T askT racke r DataNod e NameNode HDFS T askT racke r .  .  .   \037 1.       2.   -     3.     4.   4.1.1   Distributed File Systems   - affecting the other tasks.

262      CHAPTER 9/CLUSTERING  A PPROA C HES    Clustering algorithms:  Clustering  points in turn and assign them to the cluster  in which they best \037t.                 This family of  algorithms is of the point-assignment type  k  clusters for some  k k point assignment, and an optional last step is  during the \037rst pass.       The BFR algorithm:  This algorithm is a  K -means designed to handle data  enumerate the clusters.      The CURE algorithm:       A generalization of the  DGIM Algorithm (for counting 1s in the  uses buckets similar to those of DGIM, with     E   1.   -

140      MS 6.8.2   The Bloom Filter A  \036 can be made arbitrarily small. n -element sets  S  \035   s 1 ,  s 2 , \205,  s n U ,  with | U   |  \035   u   \037   n . x   \027   U  is  x  \027   S   so that:   1.   x   \027   S .   2.   x  may or may not be in  S x   \026   S m  bits, with  k  independent hash functions  h 1 , \205,  h k  that map each key in  U  to the set  R m   \035   0, 1, \205, ( m  h i   maps a uniformly at random chosen key  x   \027   U   to each element of  R m h 1 ( x ), \205,  h k ( x )] is equally likely to be any of the  m k   k   R m .     m  bits of  B     x  into  S.  Compute  h 1 ( x ), \205,  h k ( x )   and set B[h 1 (x)]  \035  B[h 2 (x)]  \035 \037 \205  \035  B[h k (x)]  \035  1    x  \027  S.  Compute  h 1 ( x ), \205,  h k ( x ) . 1 (x)]  \035  B[h 2 (x)]  \035 \037 \205  \035  B[h k (x)]  \035 A lgorithm

E XER C ISES      263 K clusters.   2.   - - gram.   3.   Both  K -means and  K -medoids algorithms  K -means in  K The goal of  K -medoid algorithm is the same  as  K K K initial clustering in both cases.)   4.   - - the point (1, \0353, 4).   5.   10), (5, 2), (6, 8), (7, 10), (9, 3), (10, 5),  clusters:    compute N, SUM, and SUMSQ.    dimensions.   6.   p   \037  3  clustering algorithms is  k -means with  k   \037     7.   - points.   8.   - thest points, and at each step add the point  - viously selected points is maximum.     x   \037  (0,0);  y   \037  (10,10);  a   \037  (1,6);  b   \037  (3,7);    c   \037  (4,3);  d   \037  (7,7);  e   \037  (8,2);  f   \037  (9,5).     x  and  y will be added.

  6.8 MS      141   kept small while using considerably less space than any exact method. 6.8.3   Analysis of the Bloom Filter S S - n , the bit-array length,  m  the number of members  of  S , and  k   1.   m   section.    2.   k  hash functions is (1 \226 1/ m ) k .   3.   n speci\036c bit is still 0 is  f   \035  (1 \226 1/ m ) kn  \035  e \037 kn \025 m .    4.   k (1 \226 (1 \226 1/ m ) kn )  k )   \035  (1\226  e \037 kn \025 m  ) k   5.   k  of hash functions),    m -   6.   m / n  k  f same time.   7.   Let  g  \226  ln ( f     ) \226  kln (1\226  e \037 kn \025 m ) k .  p   \035   e \037 kn \025 m g  is  dg dk p kn m p p \037\036 \035\034 \036 ln () 1 1       k k m n \037\036 \035 \034 \033 \032 \031 \030 (l n) 2  

  8.3 LGOR I THM  F OR F I ND I NG FREQUENT ITEMSETS      209 8.3.3.2   possible pairs of items that actually appear in some basket may not be t\oo high. i, j \023   i   \023   j   \023   n, i ,  j ,  c ] , meaning that the count of pair { i, j } with  i   \022   j  is  c . basket. [( )( )] / nn n \037\037 12 6 [( )( )] / 41 26 nn n \037\037 E xample 9 1000 2 51 0 9 \037 \036 \035 \034 \033 \032 \031\030 10 45 10 78 n k \037 \036 \035 \034 \033 \032 \031\030 . \021  10 8  pairs 

8      A C S - -    -   -    S ummary                E   1.   topic.    insights.

  4.1   MAP R EDU C E AND  T HE  N C K      71 4.1.1.1   Google File System   -   - data mutations. 4.1.1.2   Hadoop Distributed File System   4.1.2     - machine. 4.1.2.1   Case Study

264      CHAPTER 9/CLUSTERING  A PPROA C HES     A ssignments   1.   K -mean)  algorithm on large set of 3-d points using    2.      R   1.       2.   Scaling Clustering Algorithms to Large      3.   -     4.   (2009).  Book,      5.       6.   - book   7.   -   8.   - . 

142      MS     k 1 2 0 6185 \037 \036 \035 \034 \033 \032 \031 k mn (. ) /       or   k m n e \037 lo g2     As  m n m ,  n  and  k   (a)   m / n   \035  6,  k   \035  4,  Pr \035  0.05   (b)   m / n   \035  8,  k  \035  6,  \035  0.02 E xample 3  S  of  n   \035 U   \035  10,000  N   \035 \037 k S  is a false  k ? 20 k 20 k   20 k ) k min 20 k ) k k that is, setting  k   \035 k   \035  4 is slightly worse:  k 20 k   \033 k   at  k   \035  30. k - bottleneck.

E XER C ISES      9   2.   A   Consumer Complaints site like com -     queries.   3.   in    them.

210      CHAPTER 8/FREQUENT ITEMSET  MI N I NG that number of integers or 1.35  \021  10 9 much less space than the triangular matrix. 8.3.4   When  n and thus 2 n candidate sets    D I  and two sets  X ,  Y   \035   I . Then, X ,  Y   \035   I  \032 Y )  \023 X ) - -   1.   An itemset is  closed  if none of its immediate itemset has the same count as the itemset.   2.   An itemset is    3.   An itemset is 

72      CHAPTER 4/MAP R EDU C E   the \037le hdfs-site.xml. next block of data. th  \037 1.     2.     3.    

        mender system.       mender system.    LEARNING OBJECTIVES 10 Recommendation Systems   10.1  I 10.1.1   What is the Use of Recommender System?  - 10.1.2   10.1.3   What Does Recommender System Do? - - can be context-dependent. 

  6.9   COUNTING DI S TIN C T  E LE M ENT S  IN A STREA M      143 \037 6.9 ounting Distinct  E lements in a  S The    6.9.1   X \037 x 1 ,   x 2 ,   \205,   x m \037 \032 \037 \027  [ n ] m F 0  be the number of distinct  elements in  X F 0 Constraints:    1.     2.   (min ( n ,  m   3.   \023   \033   {   }  F 0   \035  4  \035  |{ }|. c ( i i  U ,  O n ],  n i - i n   \035  2 32 N F 0 n  log 2 n 2 n  F 0  can be as large as  n , so again the synopsis is  6.9.2   The Flajolet\036Martin Algorithm The principle behind the FM algorithm is that, it is possible to estimat\e the number of distinct    elements  e  

  8.3 LGOR I THM  F OR F I ND I NG FREQUENT ITEMSETS      211 \037   1.   {apple, beer}   2.   {apple, beer}   3.     4.     5.   s   \037  3.   Closed? Closed  {apple} 4 No No No {beer} 5 No 3 No No No {apple, beer} 4 2 No No No No 3 2 No No No information, but also the exact count. 8.3.5   The Apriori Algorithm

  4.1   MAP R EDU C E AND  T HE  N C K      73 4.1.2.2   Receiving the Output 4.1.2.3     \037 1.     2.     3.     4.     5.     6.     7.     computation.   -

144      MS   m m   Choosing  m log ( m )].    the  k k R N  N   \035  2 R    h  that maps each of the  n  elements to at least log 2 n  bits.    a , let  r ( a h ( a ).    R   \035  the maximum  r ( a ) seen.    Estimate  \035  2 R . A lgorithm E xample 4  r ( a )  \035 h ( a )  \035  r ( a )  \035  2 E xample 5    . Let  h ( x )  \035  3 x  \034  1 mod 5.    h  applied to each item) is 4,5,2,4,2,5,3,5,4,2,5,4   11, 101, 100, 10, 101, 100    r ( a    R   \035  maximum  r ( a 2   \035  4.

212      CHAPTER 8/FREQUENT ITEMSET  MI N I NG s rather than one pass. Let  s n s n .  items  Item counts Pass 1 Pass  2 Frequent items Main memory Counts of pairs of frequent items (candidate pairs)   8.3.5.1   The First Pass of Apriori 1 to  n array of counts; the  i th i .

                        LEARNING OBJECTIVES 2 Hadoop   2.1  I   information  - -     2.2   What is Hadoop?  

74      CHAPTER 4/MAP R EDU C E 4.1.2.4   \037 1.     2.     3.     conditions.   4.     5.     6.     completed. 4.1.2.5   Points to Ponder \037 1.       2.     3.            A set of nodes is bonded together as a single-distributed system.    \037\037   4.     5.  

266      CHAPTER 10/ R E C S TEM S   10.2  Model for  R ecommendation  S ystems -   1.     2.     1.   -   2.   Content-based systems:  - -   10.3 ollaborative-Filtering  S ystem 10.3.1   the peers for that unseen item.

  6.9   COUNTING DI S TIN C T  E LE M ENT S  IN A STREA M      145   1.   h ( a )   hashes  a N   2.   Then  h ( a ) is a sequence of  log 2 N \226 r  fraction of all  a r    \036  of  a    \036  of  a    r   \035 about four distinct items so far    3.   r r. h   ( a ), ends in at least  r \037 r m R   \022   r  ( R  is max.  P  ( R  \022   r )  \035  1 \226 (1 \226 2 \037 r ) m \037 r  is small, 1 \226 (1 \226 2 \037 r ) m   \021 \037 1 \226  e \037 m 2 \037 r   1.   r   \036 \037 m , 1 \226 (1 \226 2 \226 r ) m   \021  1 \226 (1 \226  m 2 \226 r )  \021   m /2 r   \021  0.   2.   21 12 11 2 rr mm me r \036 ,( ) \037\037 \036\037 \036 \037\037 \037   Thus, 2 R \037 m . 6.9.3   R R R   \034   k     the   k     impossible to obtain a close estimate. A common solution is to combine b\oth the mean and the median:   1.   k \020 l  hash-functions and split them into  k l  ).   2.   l   3.   k

  4.2   MAP R EDU C E      75     -   6.       7.     4.2   Map R educe - - - - k 1 ,   v 1 ) as  k 2 ,  v 2 ( k 1 ,  v 1 )  \036 \036  ( k 2 ,  v 2 ) \036 \036  ( k 2 ,( v 2 ,  v 2 , \205,  v 2 ))  \036 \036  ( k 3 ,  v 3 ) k 2 ,( v 2 ,  v 2 , \205,  v 2 k 3 ,  v 3 ( k 2 ,   v 2 ( k 3 ,  v 3

12      CHAPTER 2/ H ADOOP -   tasks:   1.     2.   2.2.1   Why Hadoop? E xample 1 1.   2.   \037  10,000 s or 3 h! 3.             E xample 2 1.   2.   local storage with 50 Mbps, it will take 33 min. 2.2.2   Hadoop Goals   1.   Scalable:    2.  

  10.3   S TEM      267 turns out to be si ma b rr rr rr rr ap ab pb pP ap a pP bp b (, ) () () () () ,, ,, \037 \036\036 \036\036 \035 \035 \034 \034 22 p pP \035 \034 a b r a,p a p P a \224 and \223 b \224. pred ap r si ma br r si ma b a bp b bN bN (, ) (, )( ) (, ) , \037\036 \035\034 \033 \033 \032 \032 i 10.3.2   Collaborative Filtering Example -   5  3  4  4  ?  3  1  2  3  3  4  3  4  3  5  3  3  1  5  4  1  5  5  2  1 

  8.3 LGOR I THM  F OR F I ND I NG FREQUENT ITEMSETS      213   m n i  is either 0, if item  i 1 to  m  if item  i 8.3.5.2   The Second Pass of Apriori the second pass is 2 m 2 n 2 -   1.       2.       3.     Item counts Pass 1 Pass  2 Counts of pairs of frequent items Frequent items Old item  # Main memory  

76      CHAPTER 4/MAP R EDU C E 4.2.1     n - 4.2.2   i i \224 (0 to  i v v 2, \205,  vn v v vn 4.2.3   v and \223 v 4.2.4   Combiners

  2.3   CORE  H ADOOP COMPONENTS      13   3.     4.   - machines. - (   2.2.3   Hadoop Assumptions   1.     2.     3.     4.     5.     6.     7.     2.3 C omponents   1.     2.     3.  

146      MS R m some small multiple of log 2 m . 6.9.4   \037 6.10   Querying on Windows \037  C ounting Ones in a Window - : data elements  N  N  Past n  =  6F utur e qw er ty ui opasdf ghj kl zxcvbn    m qw er ty ui opas df ghj kl zxcvbn m qw er ty u   i   opas df gh jk lz xcv bnm qw er ty ui opas df ghj kl zxcvbn m  

268      CHAPTER 10/ R E C S TEM S   1.   and    2.     3.     3  1  2  3  3  2.25 0.85 4  3  4  3  5  3.5 0.7 3  3  1  5  4  3 1  5  5  2  1  3.25 \0360.79   1.     2.   -   3.     1.   ( m  \037 n ,  m   \037  |users|,  n   \037  |items|)       2.  

  4.2   MAP R EDU C E      77 w  appears  k   k k - The doctor ate an apple The engineer ate banana and apple The  1 Ov erall wo rk  count process The  1 Engineer  1 Engineer [1] Apple [1,1] Banana  1 Banana [1] Banana,  1 And [1] And,  1 An [1] Ate [1,1] Doctor [1] The [1,1] The ,  2 Doctor ,  2 Ate ,  2 An,  1 The ,  2 Doctor ,  1 Ate ,  2 An,  1 Apple ,  2 Engineer ,  1 Banana,  1 And,  1 Apple ,  2 Engineer ,  1 And  1 Doctor  1 Ate  1 Ate  1 An  1 Apple  1 Apple  1 Mapper input Mapping Shuffling Reducing Final result   \037\036 M  \035  large corpus of text.   \036   v_i ) \037\036 iv_i )   A lgorithm

214      CHAPTER 8/FREQUENT ITEMSET  MI N I NG 8.3.5.3   k k k   \020 k   1.   C k k -   2.   L k   k .   Count the items All item C 1 C 2 C 3 L 1 L 2 All tr iples from  L 2 Count the pairs Filter Filter Constr uct Constr uct All pairs of items from  L 1   E xample 10 Let  C 1   \037  { { b } { c } { j } { m } { n } { p 1.   C 1 2.   L 1   \037  {  } 3.   C 2   \037  { { } { } { } { c,j } { c,m } { j,m } } 4.   C 2 5.   L 2   \037  { { } { } { c,m } { c,j } } 6.   C 3   \037  { { } { } { } { c,m,j } } 7.   3 8.   L 3   \037  { { } }

14      CHAPTER 2/ H ADOOP   4.     2.3.1   Hadoop Common Package S SH - 2.3.2   Hadoop Distributed File System (HDFS) -   1.     2.     3.   A \037le consists of many 64 MB blocks. 2.3.2.1   Main Components of HDFS 2.3.2.1.1   NameNode \036 1.     2.     3.   inode  to the list of blocks and locations.

  10.4   B A S ED  R E C S      269 n si ma b ab ab (, ) \036\036 \036\036 \036\036 \037 \036 \035 si ma b rr rr rr rr ua uu bu uU ua u uU ub u u (, ) () () () () ,, ,, \037 \036\036 \036\036 \035 \035\035 \034 \034 22 U U \034 U a  and  b .   10.4 ontent- B ased  R ecommendations 10.4.1   - - n

  2.3   CORE  H ADOOP COMPONENTS      15   4.     5.   2.3.2.1.2   DataNodes   1.     2.   DataNodes Replication Wr ite Rac k  2 Rac k  1 DataNodes HDFS architecture Metadata (Name , replicas ,...): /home/user/data, 3,.... NameNode Client Client AB B D A CD BA CD A C Bloc k ops Metadata ops Read  

  6.10   D O WS  \037 COUNTING  O NE S  IN A WIN D O W      147 of 1s in the last  N    X n th  transaction or not.  X  in the last  k  sales? 6.10.1   Cost of Exact Counting k  bits for any  k   \017   N , it is  N N   N N  sequences of  N N   w  and  x  that  k w  or  x - tions which is the same.  E xample 6  w   \035  1001 and  x   \035 k N - N   \035 N     - 6.10.2   The Datar\226Gionis\226Indyk\226Motwani Algorithm O(log 2 N   N  bits, and enables the estimation of the number of 1s in the  \036 .

  8.4 ANDL I NG  L ARGER  D I N  M A I N  M      215 E xample 11 \037  { 1.   { a ,  b } 2.   { a ,  } 3.   { a ,  } 4.   {  } 5.   { a ,  } 6.   { a ,  } s   \037   1.   (a)   C 1   \037  {{ a }, { b }, { c }, { d }, { e } }. (b)   C 1 . (c)   L 1   \037  { { a }, { b }, { c }, { d } }.   2.   (a)   C 2   \037  { { a, b }, { a, c }, { a, d }, { }, { }, { c, d } }. (b)   C 2 . (c)   L 2   \037  { { a, b }, { a, d }, { }, { } }.   3.   (a)   C 3   \037  { { }, { }, { c, d That is, { } should not be in  C 3  since { c, d } is not in  L 2 . (b)   C 3 . (c)   L 3   \037  { { } }.   4.   C 4   \037  {empty set }.   8.4   - k k  itemsets, but 

78      CHAPTER 4/MAP R EDU C E Points to Note   1.   - pute nodes.   2.   in parallel. 4.2.5   Details of MapReduce Execution 4.2.5.1   -   4.2.5.2   Responsibilities of MapReduce Framework \037 1.     2.     3.     4.     5.     6.     7.  

148      MS of a  timestamp N - stamps modulo  N 2 N N N - k k 10 10 11 00 01 01 01 01 10 10 11 11 10 1 Arrival  ti me Ti me st am ps 76 54 32 1 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 Elem ent s N     1.     2.   N   \034 2 N 2  log 2   N i \224  j i j j  is at most log 2 N log 2  log 2 N N

270      CHAPTER 10/ R E C S TEM S   1.     2.     1.   Lexical similarity:    2.         topological   similarity using   ontologies   to de\037ne    a     -     to       text corpus. -

216      CHAPTER 8/FREQUENT ITEMSET  MI N I NG k   transactions  ef\037ciency in later stages. C 2 C 2 . 8.4.1   L i  to form the set of candidate  large itemsets  C i  \020\033 1  L i  with  L i   on   ( i C i  \020\033 1  so as to determine  L i  \020\033 1 - C i L i  will be. An algorithm  C i L i C i k the database, PCY accumulates information about candidate ( k   \020 that all possible ( k   \020 than or equal to  s number of itemsets in  C i . than 10 \026 integers and second an array to count those integers. the pair only affects the single integer in the bucket.

  4.2   MAP R EDU C E      79 4.2.5.3   MapReduce Execution Pipeline \037 1.           2.      de\037nes the  to decide the number ( )   de\037nes  - ber ( ) of mapper jobs.   class ,  is inside the mapper task.  map method.   3.   par - titioner   4.     5.      

16      CHAPTER 2/ H ADOOP   2.3.3   MapReduce   1.     2.   - 3 Get input files in 1 Cop y input file s 2 Submit job :User 5 Upload job inf o 4 Create splits 6 Submit job 8 Read job files 7 Initializ e job :T askT racke r 9 Create maps and reduces JQ JS M/R 10 Hear tbeat 11 Hear tbeat 12 Assigns task 13 Read into local disk JQ:  Job Queue M/R:  Maps and Reduces JS:  Job Scheduling H 1 ,  H 2 : T askT rackers H 1 H 2 :DFS :JobT racke r :Client  

  10.4   B A S ED  R E C S      271   1.     2.     3.     4.   b 1 ,  b 2  be two items.  sim( b 1 ,  b 2 )  \037\036 b 1 )  \035 b 2 b 1 )  \034 b 2 )) 10.4.2   i  and  document  j TF-IDF( I , j )  \037  TF( I , j )*IDF( i )  TF fr eq ma xOth er s (, ) (, ) (, ) Ij Ij Ij \037 I ,  j I j I ,  j - j IDF( i )  \037  log ( N / n ( i ))

  8.4 ANDL I NG  L ARGER  D I N  M A I N  M      217 - old  s the bucket is less than  s the second pass. - \033 FOR (each basket): FOR (each item in the basket) : FOR (each pair of items): { hash the pair to a bucket; add 1 to the count for that bucket;} A lgorithm Count all pairs  {i, j}  that meet the conditions for being a  candidate pair : 1.   Both  i  and  j   2.   The pair  {i, j} 1  (i.e., a  ) A lgorithm

  6.10   D O WS  \037 COUNTING  O NE S  IN A WIN D O W      149 DGIM algorithm.   1.     2.   1s 2 .   That explains the  O(log log  N   )  bits needed for storing the  number of 1s.   3.   one  or  two  buckets with the same   of  1s  exists.   4.   .   5.   .     6.   \032   N  time units in the past. 2 of si ze  4 2 of si ze  8 N At least 1 of size 16. Partially beyond window. 2 of si ze  1 1 of si ze  2 1 001010110001011010101010101011010101010101110101010111010100010110010   N N can be maximum  N j . Thus  j 2   N . Thus,  2   N N N ) bits, the  N  is O(log 2 N ). 6.10.3   Query Answering in DGIM Algorithm C  be the count of the  1 and  C C/ 2.

80      CHAPTER 4/MAP R EDU C E   7.   placed in this cache. 4.2.5.4   \037 1.     2.     3.     4.     5.    message to the      6.     7.     8.   it completes the task.   9.     10.   4.2.6     periodically   

218      CHAPTER 8/FREQUENT ITEMSET  MI N I NG the baskets is 10 10 2 9 \037 \036 \035 \034 \033 \032 \031   \037  4.5  \021  10 10  pairs s s 250 million buckets. - - Hash tab le f or pairs Counts of candidate pairs Bitmap F requent items Item counts Main memor y P ass  1P ass  2  

272      CHAPTER 10/ R E C S TEM S N  n ( i ) is the number of documents in which  I   1.     2.     3.   Limiting to the top  n   4.     5.     6.   10.4.3   -

  4.3 LGORITH MS   US ING MAP R EDU C E      81   4.3 lgorithms Using Map R educe - - org. - \034   \033 . map (  and   ,   pair A lgorithm //    //  A lgorithm

  2.3   CORE  H ADOOP COMPONENTS      17 -   1.     2.     3.     4.   \036 1.     2.   2.3.3.1   Main Components of MapReduce   1.     2.     3.     M R  fragments, then  M  and  R  should  R M   \037  2,00,000 and  R   \037  

150      MS     1.   Estimated: 1  \034  1  \034  2  \034  4  \034  4  \034  8  \034  8  \034  (1/2)*16  \035  36    2.   \034  1  \034  2  \034  4  \034  4  \034  8  \034  8  \034  7  \035  35 k  (1  \017   k   \017   N ) bits:   1.   b  with the earliest timestamp that includes at least some of the  N   2.   b . (   bucket ).   3.   b .  10010101100010110101010101010110101010101011101010101 11010100 010110010 Current state of the stream: Bit of value 1 arrives 0010101100010110101010101010110101010101011101010101110101000101100101 Two orange buckets get merged into a yellow bucket 0010101100010110101010101010110101010101011101010101110101000101100101 0101100010110101010101010110101010101011101010101110101000101100101101 Next bit 1 arrives; new orange bucket is created, then bit 0, then bit  1 Buckets get merged\205 0101100010110101010101010110101010101011101010101110101000101100101101 State of the buckets after merging 0101100010110101010101010110101010101011101010101110101000101100101101  

82      CHAPTER 4/MAP R EDU C E 4.3.1   L, M  and matrix B has dimensions  M, N \037 1.   i , j ) of I, emit (( i , k ), A[ i , j ]) for  k  in 1,\205,  N .   2.   j , k ) of B, emit (( i , k ), B[ j , k ]) for  i  in 1, \205,  L. key  \035  ( i , k ) \035 j  (A[ i , j ] * B[ j , k ]) j  (A[ i , j ] * B[ j , k ]) MapA fo r(i=0 ;  i<n;  i++) fo r (j=0;  j<m;  j++) send  ke y(i,j) MapB f or(k=0;  j<i;  k++) fo r (j=0;  i<m;  j++) send  ke y(j,k) Sor t i,k V alues Reduce1 Multiply v alu e ke y[i,j] x  ke y[j,k] Reduce2 Sum  va lues f or a  key Matr ix  B NxL ke y:-j,k Matr ix  A NxM ke y:-i,j Matr ix AxB NxL ke y:-i,k     for ( i ,  j ,  a ij    emit( i ,  a ij  *  v [ j ])   \035  0      \032\035     A lgorithm

  8.4 ANDL I NG  L ARGER  D I N  M A I N  M      219 s . s s P .  M - mately  M P/M 4 P M s \037  or  M p s \037 4 An example illustrates some of the steps of the PCY algorithm. E xample 12 D \037 TID  1  1,3,4  2  2,3,5  3  1,2,3,5  4  2,5   Scan D along with counts. Also form possible pairs and hash them to the\ buckets.   {1}  2  {2}  3  {3}  3  {4}  1  {5}  3 

18      CHAPTER 2/ H ADOOP     1.   The RM has a scheduler that takes into account constraints such as queue\ capacities, user-limits,    2.     applications.   3.   the   RM.   4.     2.4   Hadoop  E cosystem     1.     2.  

220      CHAPTER 8/FREQUENT ITEMSET  MI N I NG T1 {1,3}:2, {1,4}:1, {3,4}:3   T2 {2,3}:1 , {2,5}:3, {3,5}:5   T3 {1,2}:4, {1,3}:2, {1,5}:5, {2,3}:1, {2,5}:3, {3,5}:5 T4 {2,5}:3   1  2  3  4  5  Count  3  2  4  1  3  C 1 - E xample 13 1.    s  is 10,000. 2.   3.   4.   5.   P 6.   7.   8.    P once. S

  6.10   D O WS  \037 COUNTING  O NE S  IN A WIN D O W      151 E xample 7 k   \035 - most bit) be  t t  \226 1 and  t t  \226 4, is also completely included.  t than  t with timestamp  t   r  r  \226 1 r  \226 1  r \034  2  \034  4  \034   \035   \034  2 r  \226 1   \035  2 r   be 50 \036 .    1.   \036   2.   r   3.    1  \034  2 r  \037 1   \034  2 r  \037 2 \034 \037 \035\034 \034 \037 1  \035  2 r     4.   Estimated:  2 r  \037 1   \034  2 r  \037 1   \034  2  r \037 2   \034   \035   \034  1  \035  2 r   \034  2 r \0371  \037 1  Thus, the estimate is at most 50 \036 .  6.10.4   Updating Windows in DGIM Algorithm N DGIM constraints.

  2.4 ADOOP  EC OSYSTEM      19   3.     4.    Scripting platform.   5.     6.     7.     8.   2.4.1   HBase 2.4.2   Hive - be divided into buckets. Scr ipting (Pig) Machine lear ning (Mahout) Distr ib uted processing (MapReduce ) Columnar database (HBase) Data transf er Hadoop to RDBMS (SQOOP) Hadoop distr ib uted file system (HDFS) Quer y (Hi ve ) Wo r kfl ow  and scheduling (Oozie) Coordination (Zook eeper)  

274      CHAPTER 10/ R E C S TEM S -   1.   -   2.     3.   maximum possible cosine distance.  10.4.5   Classi\036cation Algorithms - - which classi\037es the item as liked or not. N

  8.4 ANDL I NG  L ARGER  D I N  M A I N  M      221 S , what is  P S   \037  300,000,000;  P   \037 for  S  and  \026 P  for that  S . 8.4.2   The Multistage Algorithm First hash ta bl e Secon d hash ta bl e Bitmap  1 F req.  items Counts of   candidat e pair s Bitmap  1 Bitmap  2 Fr eq .  items Item count s Main memor y P ass  1 Count items Hash pairs{i, j} Hash pairs {i, j} into Hash2 iff: i, j are frequent , {i, j} hashes to   freq.   bu ck et in B1 Count pairs {i, j} iff: i, j are frequent , {i, j} hashes to freq.   bu ck et in B1 {i, j} hashes to freq.   bu ck et in B2 Pa ss  2P ass  3  

152      MS   1.   N   2.   2 cases:   0  or  1   3.       4.      1 indicate the time .    , than  .    ,    And so on \205 \037 6.11   Decaying Windows - f   \033 - 6.11.1  

  4.3 LGORITH MS   US ING MAP R EDU C E      83 4.3.2   MapReduce and Relational Operators \037 1.     2.                    3.   4.3.3   Computing Selections by MapReduce \037 1.   t t ,  t t .   2.   to the output.   if tuple satis\037es  C :       A lgorithm

     275 N    S ummary    suggestions to a user when abundant     \037ltering and content-based \037ltering.    and items with its descriptions as input, \037nds           Content-based systems    Another  all items is built. 

  6.11   DE C D O WS      153 - n n i i   th  ticket  N 6.11.2   Describing a Decaying Window   a 1 ,  a 2 , \205,  a t a 1 a t element. Let  c  be a small constant, such as 10 \2266  or 10 \2269 ac t i i t \037 \036 \037 \037 \035 1 0 1 1 ()   c , would put equal  c a t \034 1   1.   c .   2.   a t \034 1 . c

222      CHAPTER 8/FREQUENT ITEMSET  MI N I NG -   i, j   1.   Both  i  and  j   2.   { i, j - to be a candidate, the pair { i, j   1.   Both  i  and  j   2.   { i, j   3.   { i, j   - counting them.

84      CHAPTER 4/MAP R EDU C E   t )     t , null) 4.3.4   \037 1.   t ts t  those    ts ,  ts ).   2.   ts ts, ts ts ,  ts , ...,  ts ]) into ( ts, ts exactly one pair ( ts, ts ) for this key  ts . -      ts  \035  tuple with only the components for the attributes in S        t )    tuple g   \035 t g    g , null)   t , array  n ) //  n  is an array of nulls    t , null) A lgorithm

20      CHAPTER 2/ H ADOOP 2.4.3   HCatalog - platforms. 2.4.4   Pig 2.4.5   Sqoop 2.4.6   Oozie 2.4.7   Mahout \036 1.     2.   Classi\037cation/Categorization.   3.   Clustering.   4.  

276      CHAPTER 10/ R E C S TEM S   eview Questions   1.     2.     3.     4.   an example and explain this technique   5.   -   6.   - -   7.     8.   - ommendation system?   Laboratory  E R ecommendation  S ystem based on  User  R ating  data.txt 196,242,3,881250949 186,302,3,891717742 22,377,1,878887116 \205..     -- Loading database   \031 \037 \031  A  \037 \031  C  \037 \031  D  \037 \031\037  35 ; \031  E  \037 \031  F  \037

154      MS c ) 0   \035 a t   \034   1 contribution. \0379 - -   1.   c )    2.       3.   c c c c  is a limit on the  c Window of length 1/ c  

  8.4 ANDL I NG  L ARGER  D I N  M A I N  M      223 8.4.3   The Multihash Algorithm First hash tab le Second hash tab le Counts of candidate pairs Bitmap  1 Bitmap  2 F req.  items Item counts Main memor y P ass  1P ass  2   for a pair { i, j } to be in  C 2 i  and  j s s  is the sup - count would be  s 2   \037 both hash tables.

  4.3 LGORITH MS   US ING MAP R EDU C E      85 4.3.5   4.3.5.1   Union   1.   t t ,  t ).   2.   t output ( t ,  t ) in either case.          t )    t , null)   t , array  n ) //  n  is an array of one or two nulls    t , null) A lgorithm 4.3.5.2   Intersection t t ,  t ] associ - t t ,  t key  t t t   1.   t t ,  t ).   2.   t t ,  t t ,  t   nothing.

  2.5 HYSI C AL  A R C HITE C TURE      21 2.4.8   ZooKeeper -   2.5   Physical  A -   -  acts as both  can   

L E XER C I S E      277 \031 \037   \031 \037 rating AS rating_2 ; \031  pairs  \037 \031  I  \037 \030 \031  J  \037 \031\031 \031\031 \031\031 rating , \031\031  rating_2 , \031\031 \031\031 \031\031 \031  K  \037 \031  co  \037 \031\031 \031\031 \031\031 \031\031 \031\031 \031\031 \031\031 \031 coratings  \037 \031\037  35 ; \031 \037 \031\031 \031\031

SU MM      155 \037 \037 S ummary     in DSMS, with an emphasis on continuous     This   ,   and  .            common practice for selecting a subset of  sampling, Concise samplone etc.             buckets. Each bucket has a number of 1s that  N  with  O(log 2 N

86      CHAPTER 4/MAP R EDU C E        \035\035      t )    t , null)   t , array  n ) //  n  is an array of one or two nulls    if  n \035  2     t , null) A lgorithm 4.3.5.3     \031   S a tuple  t  t , the two functions    1.   t t , R), and for a tuple  t - t   2.   t t ,  t ).      if key  \035\035  R:     A lgorithm

224      CHAPTER 8/FREQUENT ITEMSET  MI N I NG hash table in the \037rst place.   8.5   Limited Pass  A lgorithms k k k -   8.5.1   The Randomized Sampling Algorithm is needed. s sample of 1 \026 s /100 of the baskets.

22      CHAPTER 2/ H ADOOP Rac k 5 Rac k 7 Rac k  9 C A A B DataNode  5 DataNode 3 DataNode  4D ataNode  6 Switch Switch Switch Success Success Blo ck  recie ve d NameNode File .txt Bloc k A DN3, DN 4 Bloc k B DN 5 Bloc k C DN 6 Ra ck   5 DataNode 3,5 Ra ck   7 DataNode  4 Ra ck   9 DataNode  6 File .txt Bloc k  A Bloc k  B Bloc k  C Client Switch   Cloud integration en vironment Switch Storage node HBase  VM Zook eeper  VM W eb console  VM Storage node HBase  VM Zook eeper  VM LD AP  VM Database ser ve r Cloud management VLAN Compute node Compute node We b ser ve r Machine config. 32 GB memor y 4 core 200\226320 GB disk  

278      CHAPTER 10/ R E C S TEM S \036 - - \031  O  \037 \031  P  \037  LIMIT O 60 ; \031  DUMP P ; (1,819,0.6234596040989883) (1,928,0.5490995330508588) (1,562,0.494305135376554) (1,931,0.4904910708478703) \205\205..

156      MS \036  of the     t e \037 ct  for some time-constant   c .  c \037 \037 E   1.     2.   examples of  (a)   (b)   Continuous queries. (c)   (d)       -   3.   (   - -   \036   (a)   (b)   (c)   Rs.   (d)   (e)     4.   (a)   a cache in a distributed system. (b)   \223   (c)  

  8.5 M I TED  P ASS  A LGOR I THMS      225 p m p   \021   m p   \021   m  baskets for our sample. - s p   \021   s the sample dataset. K K on disk.   1.     dataset.   2.     dataset.

  4.3 LGORITH MS   US ING MAP R EDU C E      87   else:       \035\035  [R]      t )    t , string  t t   t , array  n ) // array  n  can be [\223\222\224], [\222\223S\224], [\222R\224\223S\222], or [\223S\\224, \223R\224]    if  n \035  1 and  n [1]  \035  \223R\224     4.3.6   Computing Natural Join by MapReduce   1.   a ,  b b , (R,  a tuple ( b ,  c b , (S, c).   2.   b the form (R,  a ) or (S,  c other with \037rst component S, say (R,  a ) and (S,  c a ,  b ,  c ) such  that (R,  a ) and (S,  c   if key  \035\035  R:     A lgorithm

P ROGRA MM ING  ASS IGN M ENT S      157 (d)   an attempt is being made to cast a dupli -   5.   m   \035  1000 cells is used  n   \035  100 items,  using  k   \035  4 hash functions. Calculate the    6.   N   \035     1 0 1 0 1 1 0 0 0 1 0 1 1 1 0 1 1 0 0   1 0 1 1 0 (a)   for  N   \035  24? (b)   (c)   in the latest  k   \035  14 bits of this    (d)   - (e)   k   \035   7.   - - possible elements, 1, 2, \205, 10 that could  element  x x   \034   11).  \034  7  \035   - element 8 is 1001.     - ing seen 4 distinct elements.   8.   1, 6, 1, 5, 9, 2, 3, 5. Let the hash functions all  be of the form  h ( x )  \035   ax   \034   b  mod 16 for some  a  and  b - the hash function is: (a)   h ( x )  \035  2 x   \034  3 mod 16. (b)   h ( x )  \035  4 x   \034  1 mod 16. (c)   h ( x )  \035  5 x  mod 16.     A ssignments   1.   -   2.   number of distinct customers form any   

         of communities in a social graph.    used for community detection in a social graph.       triangles and algorithms to compute them. LEARNING OBJECTIVES 11 Mining Social Network Graphs   11.1  I - applications. -

226      CHAPTER 8/FREQUENT ITEMSET  MI N I NG   s itemsets small. 09 . s 8.5.2   - large itemsets. database. - -

88      CHAPTER 4/MAP R EDU C E   else:       list_R  \035 \035\035  R]   list_S  \035 \035\035  S]   for a in list_R: for c in list_S: 4.3.7     1.     2.     3.   function. \030 \037 A, \027   1.   a ,  b ,  c a ,  b ).   2.    Each key \223 a \027  to the  list [ b 1 ,  b 2 , \205,  b n a a ,  x x  is  \027 \027  is SUM, then  x   \035   b 1   \032   b 2   \032  \267 \267 \267  \032   b n , and I   is  MAX, then  x  is the largest of  b 1 ,  b 2 , \205,  b n .   for ( a ,  b ,  c    emit( a ,  b )   A lgorithm

158      MS SNAP dataset; see links to datasets in the    3.     4.   dataset to count the number of hits on a par - \037 \037 R   1.     SIG -   DOI \035 10.1145/776985.776986 http://doi. acm.org/10.1145/776985.776986.   2.   et al.   -   DOI \035 10.1145/543613.543615 http://doi. acm.org/10.1145/543613.543615.   3.   -   edition.   4.     15\03716.   5.   - R.     6.     -   (SIGMOD  DOI \035 10.1145/1066157.1066159 http:// doi.acm.org/10.1145/1066157.1066159.   7.     8.   D.   -   9.   -   SIAM J. Comput.   2002), 1794\0371813. DOI \035 10.1137/ S0097539701398363 http://dx.doi. org/10.1137/S0097539701398363.   10.   - - puter    Science

  8.5 M I TED  P ASS  A LGOR I THMS      227 itemsets will be missed. -   1.   - rithm.   2.   p , the SON algorithm divides  p s , an itemset  ps  in the chunk. I I The second pass of the SON algorithm is exactly the same as the second p\ass of the random sam - I I I su pp  ( Ip s ) \037 p /   chunks, su pp  ( I p ps ) \037 \036 \035 \034 \033 \032 \031 1 in the full dataset. T

  2.6 ADOOP  L      23 - example, if node  A  contains data ( ) and node  B  contains data ( node  B ) and node  A     2.6   Hadoop Limitations \035\035 2.6.1     platform 

280      CHAPTER 11/MINING SO C IAL  N ETWORK  G RAPH S   11.2 pplications of  S ocial  N etwork Mining   1.   has many social connections.   2.     3.   -   4.     11.3 ocial  N etworks as a  G raph   and the edges    -     which may   

   on textual analysis.    manipulated due to term spam.    techniques.             LEARNING OBJECTIVES 7 Link Analysis   7.1  I  

  4.3 LGORITH MS   US ING MAP R EDU C E      89     v 1,  v 2,...]) v 1,  v attributes. \036 \036 i })  \036 i )) 4.3.8   I  \026   J  with element  a ( i ,  j i j  J  \026   K  with elements  b ( j ,  k j k  \226 1.  Then, matrix C  \035  A*B has dimension  I  \026   K  and elements  c ( i ,  k c ( i , k )  \035  sum of  a ( i ,  j )* b ( j ,  k ) for  j j  \226 1 Let IB  \035 JB  \035 \035 KB  \035 NIB  \035 \035  (I \226 1)/IB  \032 \037 1 NJB  \035  number of A column  \035 \035 \032 \037 1 NKB  \035 \035  (K \226 1)/KB  \032 \037 1

228      CHAPTER 8/FREQUENT ITEMSET  MI N I NG 8.5.3   The SON Algorithm and MapReduce candidate itemset in the whole dataset.   1.   s  to  ps p F F   2.     3.   C ,  v C v   4.   s s map(key, value): //value is a chunk of the full dataset Count occurrences of itemsets in the chunk. A lgorithm

24      CHAPTER 2/ H ADOOP 2.6.2     2.6.3   Not Fit for Small Data 2.6.4   Potential Stability Issues 2.6.5   General Limitations    S ummary    contrast to traditional distributed system,     multiple compute nodes.         \037 the mapper transforms the input data    \037   

  11.3   SO C IAL  N ETWORK S  A S  A  G RAPH      281 11.3.1   Social Networks   nodes   that      -   1.   companies, documents, computers, etc.    2.     and      3.   -   4.     5.   - - 11.3.2   Social Network Graphs -

90      CHAPTER 4/MAP R EDU C E \035     \032 \037 1), I) \226 1 columns JB * jb    \032 \037 1), J) \226 1 \035     \032 \037 1),J) \226 1 columns KB * kb  \032 \037 1), K) \226 1 \035     \032 \037 1), I) \226 1 columns KB *   kb  \032 \037 1), K) \226 1 \035 \035 \037\035 \026 \037 JB and NIB * NJB blocks. \026 \037 KB and NJB * NKB blocks. \026 \037 KB and NIB * NKB blocks. smaller dimension. The matrix cell A( i , k ) is the block cell A[ i /IB, k/KB]( i  mod IB,  k  mod KB), and similarly for I and   C. i , k ) is the matrix cell A(ib * IB  \032 \037 i, kb * KB  \032 \037 k), and similarly for B and C. 4.3.9     parallelization; this is discussed in Case 2. 0 to NIB \2261.

160      CHAPTER 7/LINK  A NA L YSIS   7.2   History of  S E ngines and  S pam   1.   - culean task.   2.   spam   1.  

  8.5 M I TED  P ASS  A LGOR I THMS      229 8.5.4   - itemsets is a small constant. for itemset in itemsets: if supp(itemset)  \017\037  p*s emit(itemset, null) reduce(key, values): emit(key, null)   map(key, value): // value is the candidate itemsets and a chunk // of the full dataset Count occurrences of itemsets in the chunk. for itemset in itemsets:     emit(itemset, supp(itemset))   reduce(key, values):      result  \037  0      for value in values:          result  \020\037  value      if result  \017\037  s:          emit(key, result)

282      CHAPTER 11/MINING SO C IAL  N ETWORK  G RAPH S E xample 1 somebody or does not.  Jack Kris Pete Mary Bo b Alex Ev e Ti m   E xample 2     The 

  7.2 S EAR C H  E NGINES AND  S      161 Sho w spam page Sho w or iginal page with misleading content Human Cra wler Is request from human user or search engine?          -      2.  

SU MM      91    S ummary       discussed.       \037   tuples that meet criteria. \037   \037   \037   \037      Combiner:     \032   NIB   *   \035  J * (I  \032 \037 \032 \037 NKB * I)  \034  (I  \032 \037   \034\035  jb  \034 \034\035  jb  \034 is NIB * NKB.

L E XER C ISES      25   eview Questions   1.     2.     3.     4.     5.   -   6.   explain.   7.     8.     9.   why is it pursued in HDFS?   10.     11.     12.   small \037les?   13.     14.     15.     16.     17.     18.     19.       Laboratory  E A.        

26      CHAPTER 2/ H ADOOP           1.       $ sudo yum -y install wget   2.       $ mkdir temp   3.       $cd temp   4.       \034   5.       $ hdfsdfs -mkdir /user/cloudera/input   6.         7.       $ hdfsdfs -ls /user/cloudera/input/   8.         9.      

92      CHAPTER 4/MAP R EDU C E   eview Questions   1.   data?   2.     3.       4.     5.     6.     7.       Laboratory  E   1.     2.     3.     4.     A.   $ cat \033  students                                             \032        

162      CHAPTER 7/LINK  A NA L YSIS link analysis termed  link spam .   7.3   Page R ank   1.     2.  

  11.3   SO C IAL  N ETWORK S  A S  A  G RAPH      283 Stan Brin Pete Mark Bo b Iren e   E xample 3   Ta n Li u Ping Mark Ha n Ku ma r 2 3 1 2 1 2  

L E XER C ISES      27   10.       $hdfsdfs -ls /user/cloudera/output   11.           command:     B. B1.   1.   it sudo rights:                $ sudoadduserhdusersudo      $ suhduser   2.           $ sudo apt-get update   2.1       $ sudo apt-get install apache2        

  7.3 AGE R ANK      163 - 7.3.1   PageRank De\037nition - E  E . .   backlinks   outlinks 12 5 4 3  

L E XER C I S E S      93                   B.     1.   Local mode:     $ pig -x local       2.   $ pig     \033     C.   \033  student  \035         is:     dump [\037le_name] ;         \033  DUMP student;     (101,sushil,68.21,male)     (102,deepak,70.33,male)     (103,siddhesh,80.21,male)     (104,vikas,70.36,male)     (105,sumit,62.0,male)     (106,ankita,68.0,female)     (107,supriya,72.21,female)

28      CHAPTER 2/ H ADOOP   2.2       $ sudo apt-get install default-jdk       2.3           $ sudo apt-get install ssh   $ whichssh   o/p:usr/bin/ssh   $ whichsshd   o/p:/usr/sbin/sshd -   $ ssh-keygen -t rsa -P \223\224   $ cat $HOME/.ssh/id_rsa.pub  \034\034   $ ssh localhost   o/p: The authenticity of host \221localhost (127.0.0.1)\222 cannot be estab\lished.

94      CHAPTER 4/MAP R EDU C E     (108,neha,91.22,female)         (110,pravin,79.88,male) \033 student_name  \035 \033  dump student_name;     (sushil)     (deepak)     (siddhesh)     (vikas)     (sumit)     (ankita)     (supriya)     (neha)         (pravin)                                 (30,minal,scientist,60000)     (30,krishna,scientist,80000)         (50,rahul,chemist,80000)     (40,neha,biochemist,90000)     \033 dept  \035     \033  dump dept;        

164      CHAPTER 7/LINK  A NA L YSIS - - M  is an    n  \037  n n P i   , P j M i   column  j   ) is Mi j k (, ) \037 1 k P j  and one of these is to page  P i M ( i, j )  \036 M 5 : \035 M 5 01 00 0 00 0 1 3 1 2 1 2 00 1 3 0 00 00 1 2 1 2 01 1 3 0 \037 \036 \035 \034 \034 \034 \034 \034 \034 \034 \034 \034 \034 \034 \033 \032 \031 \031 \031 \031 \031 \031 \031 \031 \031 \031 \031 \031   (7.1) 7.3.2   PageRank Computation v n n  is the  j    th v j . 

L E XER C I S E S      95                     (30,minal,scientist,60000)     (30,krishna,scientist,80000)         (50,rahul,chemist,80000)     (40,neha,biochemist,90000)   D.     1.   The  -     \033  DUMP student;     (101,sushil,68.21,male)     (102,deepak,70.33,male)     (103,siddhesh,80.21,male)     (104,vikas,70.36,male)     (105,sumit,62.0,male)     (106,ankita,68.0,female)     (107,supriya,72.21,female)     (108,neha,91.22,female)         (110,pravin,79.88,male)     \033  dump dept;                             (30,minal,scientist,60000)     (30,krishna,scientist,80000)

L E XER C ISES      29 B2.     1.         2.       $ sudosuhduser   3.         4.       B3.   /usr/local/hadoop/etc/hadoop/hdfs-site.xml   1.     command:                     \037     \037 /usr/local/hadoop     \037     \037     \037     \037     \037     \037     \037     \037 \037    

284      CHAPTER 11/MINING SO C IAL  N ETWORK  G RAPH S   11.4 ypes of  S ocial  N etworks     1.   - -     2.   -   i     j , the    i   to   j   3.   -     -   4.  

96      CHAPTER 4/MAP R EDU C E         (50,rahul,chemist,80000)     (40,neha,biochemist,90000)         \033  x  \035     \033  dump x;     (110,pravin,79.88,male,40,neha,biochemist,90000)     (110,pravin,79.88,male,50,rahul,chemist,80000)         (110,pravin,79.88,male,30,krishna,scientist,80000)     (110,pravin,79.88,male,30,minal,scientist,60000)                                                                         (108,neha,91.22,female,40,neha,biochemist,90000)     (108,neha,91.22,female,50,rahul,chemist,80000)         (108,neha,91.22,female,30,krishna,scientist,80000)     (108,neha,91.22,female,30,minal,scientist,60000)

30      CHAPTER 2/ H ADOOP                       2.               \037   3.       $ sudomkdir -p /app/hadoop/tmp         \033 con\037guration \034\033 /con\037guration \034  tag:     con\037guration \034 \034 name \034 \033 /name \034 \034 /app/hadoop/tmp \033 \034 description \034 \033 /description \034 \034 \034 name \034 fs.default.name \033 /name \034 \034 hdfs://localhost:54310 \033 \034 description \034 The name of the default \037le system. A URI whose                 \033 /description \034 \034 /con\037guration \034

  11.5   CLU S TERING OF SO C IAL  G RAPH S      285 k k   \037 k k k  disjoint sets of nodes, with no  k   \036  2.  E xample 4 k  \036 B C A X2 X3 P1 P2 X1     11.5 lustering of  S ocial  G raphs -

  7.3 AGE R ANK      165   1.   n n v n n n n 0 1 1 1 1 \037 \036 \035 \034 \034 \034 \034 \034 \034 \034 \034 \033 \032 \031 \031 \031 \031 \031 \031 \031 \031 / / / / \037 \037   2.   Consider  M, M 5 facts: the sum of entries of any column of matrix  M a matrix of a  , also called  N m ij M i j -   3.   v v  and  M  to get  x   \036   Mv j \035 xM vm v jj j ij   \037\036 \037\036 \035   (7.2)     v j j n .  Mv 0 . After two steps, it will be  M ( Mv 0 ).    Continuing in this fashion after  k M   k ( Mv 0 ).   4.   v v     5.   -

L E XER C ISES      31   4.               \033 con\037guration \034\033 /con\037guration \034  tag: con\037guration \034 \034 name \034 \033 /name \034 \034 localhost:54311 \033 \034 description \034         /description \034 \034 /con\037guration \034   5.                   \033 con\037guration \034\033 /con\037guration \034   tag:     $ vi /usr/local/hadoop/etc/hadoop/hdfs-site.xml con\037guration \034 \034 name \034 \033 /name \034 \034 1 \033 \034 description \034        

L E XER C I S E S      97                             (107,supriya,72.21,female,40,neha,biochemist,90000)     (107,supriya,72.21,female,50,rahul,chemist,80000)         (107,supriya,72.21,female,30,krishna,scientist,80000)     (107,supriya,72.21,female,30,minal,scientist,60000)                             (106,ankita,68.0,female,40,neha,biochemist,90000)     (106,ankita,68.0,female,50,rahul,chemist,80000)         (106,ankita,68.0,female,30,krishna,scientist,80000)     (106,ankita,68.0,female,30,minal,scientist,60000)                             (105,sumit,62.0,male,40,neha,biochemist,90000)     (105,sumit,62.0,male,50,rahul,chemist,80000)         (105,sumit,62.0,male,30,krishna,scientist,80000)     (105,sumit,62.0,male,30,minal,scientist,60000)    

98      CHAPTER 4/MAP R EDU C E                         (104,vikas,70.36,male,40,neha,biochemist,90000)     (104,vikas,70.36,male,50,rahul,chemist,80000)         (104,vikas,70.36,male,30,krishna,scientist,80000)     (104,vikas,70.36,male,30,minal,scientist,60000)                             (103,siddhesh,80.21,male,40,neha,biochemist,90000)     (103,siddhesh,80.21,male,50,rahul,chemist,80000)         (103,siddhesh,80.21,male,30,krishna,scientist,80000)     (103,siddhesh,80.21,male,30,minal,scientist,60000)                             (102,deepak,70.33,male,40,neha,biochemist,90000)     (102,deepak,70.33,male,50,rahul,chemist,80000)         (102,deepak,70.33,male,30,krishna,scientist,80000)     (102,deepak,70.33,male,30,minal,scientist,60000)        

166      CHAPTER 7/LINK  A NA L YSIS    v M M  is  v  that satis\037es  v  \036   \034 Mv \034 . the matrix  M of the matrix  M - M   x k   \036   M   k ( Mv 0 )   (7.3) x k   x k x k E xample 1 M 5   v 0 15 15 15 15 15 \037 \036 \035 \034 \034 \034 \034 \034 \034 \033 \032 \031 \031 \031 \031 \031 \031 / / / / / \035 v 0 M 5  15 15 15 15 15 15 16 16 11 0 11 30 / / / / / / / / / / \037 \036 \035 \035 \035 \035 \035 \035 \034 \033 \032 \032 \032 \032 \032 \032 \037 \036 \035 \035 \035 \035 \035 \035 \034 \033 \033 \032 \032 \032 \032 \032 \032 \037 \036 \035 \035 \035 \035 \035 \035 \034 \033 \032 \032 \032 \032 \032 \032 16 13 60 21 5 11 60 31 0 0 4313 04 3 / / / / / . . \036\036 \036 1 13 0 3235 0 3235 0 6470 . . . \037 \036 \035 \035 \035 \035 \035 \035 \034 \033 \032 \032 \032 \032 \032 \032

32      CHAPTER 2/ H ADOOP /description \034 \034 \034 name \034 dfs.namenode.name.dir \033 /name \034 \034 \033 \034 \034 \034 name \034 dfs.datanode.data.dir \033 /name \034 \034 \033 \034 \034 /con\037guration \034   B4.           $ hadoopnamenode -format         $ cd /usr/local/hadoop/sbin             $ jps     o/p:             9766 Jps             (      

286      CHAPTER 11/MINING SO C IAL  N ETWORK  G RAPH S - information. K -means and  11.5.1   - \035 \034 E xample 5 

L E XER C I S E S      99                     (101,sushil,68.21,male,40,neha,biochemist,90000)     (101,sushil,68.21,male,50,rahul,chemist,80000)         (101,sushil,68.21,male,30,krishna,scientist,80000)     (101,sushil,68.21,male,30,minal,scientist,60000)                           2.   \033  A  \035 (a1:int,a2:int,a3:int,a4:int); \033  dump A;     (12,2,3,4)     (2,4,5,65)     (2,4,5,65)     (23,44,3,2)     (23,44,3,2)     (1,2,3,4)     (4,3,2,1)     (5,6,7,8)     \033  z  \035  distinct A;     \033  dump z;     (1,2,3,4)     (2,4,5,65)

L E XER C ISES      33     $ cd /usr/local/hadoop/sbin     $ stop-all.sh   B5.                                                                             \033 \034  {     \037     \037     -   \037     \037               }   }      }         \033 \034  {     \033 \034 -

  11.5   CLU S TERING OF SO C IAL  G RAPH S      287 3 4 1 2 5 6 7 8 9   K -means will  E xample 6  K -means clustering will output clusters based on the initial  K   \036 K K - ping clusters. 

  7.3 AGE R ANK      167 7.3.3   quite right.\224   1.     2.     communities belong to this component.   3.     et al   1.       2.   any pages in the SCC.

100      CHAPTER 4/MAP R EDU C E     (4,3,2,1)     (5,6,7,8)     (12,2,3,4)     (23,44,3,2)   3.       \033  A  \035 (a1:int,a2:int,a3:int,a4:int); \033  dump A;     (12,2,3,4)     (2,4,5,65)     (2,4,5,65)     (23,44,3,2)     (23,44,3,2)     (1,2,3,4)     (4,3,2,1)     (5,6,7,8)     \033  y  \035 \035\035  2;     \033  dump y;     (12,2,3,4)     (1,2,3,4)         \033 dept  \035     \033  dump dept;                             (30,minal,scientist,60000)     (30,krishna,scientist,80000)

168      CHAPTER 7/LINK  A NA L YSIS Disconnecte d T endr ils SCC OUT T ubes IN   et al .). - one-\037fth.     1.     2.   -

34      CHAPTER 2/ H ADOOP     int sum  \037  0;         sum  \035\037   }       }      }       \037           \037                                              }     }     1.         2.                 3.           $ sudo vim manifest.txt;     The content of manifest.txt is        

L E XER C I S E S      101         (50,rahul,chemist,80000)     (40,neha,biochemist,90000)     \033  y  \035 \035\035     \033  dump y;                   4.   This operator is used to generate data transformation based on columns d\ata.     alias  \035         (a)   alias  \035     (b)   gen_blk \035   \035     (c)   nested_gen_blk  \035   alias  \035   alias  \035  nested_op; [alias  \035  nested_op; \205]     };     The nested block is enclosed in opening and closing brackets { \205 }.       (d)   AS  \035     (e)   schema  \035       nested_alias  \035     (g)   nested_op  \035         (a)     Z  \035

L E XER C ISES      35   4.         5.       $ mkdir input     - \034  input/\037le1     $ hadoop fs -put input /user/hadoop   6.      

288      CHAPTER 11/MINING SO C IAL  N ETWORK  G RAPH S 11.5.2   our communities.  i j   i  and v j k v i  and  v j k \224.  E xample 7 3 4 1 2 5 6 7 8 9   A social graph. e  as  EB ( e   1.   EB (1, 2) is 4 ( \036  6/2  \035 e (1, 2) or  e (2, 3), and  e

  7.3 AGE R ANK      169 Dead en d Spider trap   7.3.4   Modi\037ed PageRank of the transition matrix  M    M k v  V  \033 \035 0 X X X P Q R \037 \036 \035 \035 \035 \034 \033 \032 \032 \032 \031 \037 \036 \035 \035 \035 \034 \033 \032 \032 \032 \037 \036 \035 \035 \035 \034 \033 \032 \032 \032 13 13 13 26 16 36 31 / / / / / / /2 2 21 2 71 2 52 4 32 4 16 24 0 0 1 / / / / / \037 \036 \035 \035 \035 \034 \033 \032 \032 \032 \037 \036 \035 \035 \035 \034 \033 \032 \032 \032 \037 \036 \035 \035 \035 \034 \033 \032 \032 \036\036 \036 \032 \032 - trates this.  

102      CHAPTER 4/MAP R EDU C E     (b)     Z  \035   k  \035     }         dept. \033  X  \035     \033  dump X;                             (30,minal,scientist,60000)     (30,krishna,scientist,80000)         (50,rahul,chemist,80000)     (40,neha,biochemist,90000)     DESCRIBE bag name is used to display the schema.     \033  describe dept;     o/p:             \033  X  \035     \033  dump X;     (10,sushil)     (10,nikhil)     (10,supriya)     (10,siddhesh)     (20,manish)     (20,mahesh)
