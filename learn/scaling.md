SERVER 1 
SERVE2

hOW WILL CLIENT DECIDE WHI SERVER TO QUERY 

LOAD BALANCER 



CLIENT 
CLIENT QUERIES  THE dns  to get the ip address of the server 

 but the  dns will not return the ip address of th server instead it will return the ip address of the    load balancer 

 Load balancer is connected t omutiple servers 


 load balancer decides


 load balancer ==== =s1,s2,s3 ==== db1,db2



 Loadbalancer 
 1.choosing  the server 
 2.Maintain health checks of server 


 There are various algorthimns 
1. round ROBBIN
 lOAD BALANCER WILL PICK SERVER 1 FOR FIRST REQUEST 
 SERVE 2 FOR  SECOND REQUEST SERVER  3 FOR THID REUEST SERVER 1 FOR  4TH REQUEST
ROUND ROBIN SEND REQUEST ONE BY ONE 
DISTRIBTUION OF REQUESTS ARE EQUAL 


DEMERIT 
WHAT IS SERVER 1 ONE SERVE 2 DEOS NOT HAVESAME CONFIGARTION EG 

SERVER 2 HAS 4GB RAM AND SERVER 1 16 GB RAM 

The load is same for all servers  are same and its not fair 


Geo based  Algorithimn

if majority of users are from india they need to hit their respective server and they want to get hte  requests 


 eg if am from india   i get to get the  request from      


 eg servers of google 
 server of  meta   x 




 Least connection algorithimn
 S1 == 30REQUESTS
 S2 == 50 REQUESTS 

 WHEN WE GET NEW REQUESTS IT WILL BE FORWARDED TO S1 as it has least requests 


 works wehn we have sticky session
 chat applacaiton
 video steraming applcaiton
 gaming setup



 disadvantages 

 AI CALLS 
 LOADBALANCER WILL KEEP UPDATING  THE NUMBER OF CONNECTIONS AGAIN AND AGAIN 

 WILL TAKE SOME TIME 



LEAST TIME ALSOGTHIM

S1 RESPONSE TIME     50MS 
S2 RESPOSE TIME      30MS 


 REUESTS WILL BE SEND TO S2

 IF SERVER HAS HIGHER  RESPONSE TIMES HTIS MEANS THAT 


 IP WILL BE PROCESSED BY LOAD BALANCER 



 IP HASH algorithimn

 EVERY REQUEST IS ASSOCIALTED WITH ANOTHER IP

 IP of a user does not change 

 If connection breaks between this session 

 mojor disvantage scaling 



Not recommended for microservice



mostly  ip has alorithim is not used 




Weighted   round robbin

s1 8gb
s2  16gb


new  request will be addressed with server with the biggest weight 






Load balancer does health checks 


how does load balancer  do health check 


Passive way 
Observing how they are repsonding to the requests 
we do not add requests to ht server 



 
 ACITVE WAY 

WE SEND REQUESTS TO THE SERVER 
Add addtional request to server and based 


Health check  

Intervals 

Time out 
FOR HOW LONG DO WE WAIT TO GET THE REQUEST 

Threshold 
unhealthy , healthy 
based on calls eg after 20 cllas alarming situation 


Database scaling 
100 gb of storage 


200 gb of data 


data will get full 

there will come a time when we can not expend the data vertically 

if   user increases traffic increases 
Create an Indian server 
Create a  gERMAN SERVER 


multiple servers for indian region
multiple databases for that region 
iNCREASES EFFFICIENY OF OUR SYSTEM BY REDUCING LATENCY 


Replication and aprtiioning 
replicaiotn === copy data from one database to ther databases 


aprtioning is diving data and having different databases serve the data 



Replicaiotn 

keeping copy of data 
SINGLE POINT OF FAILURE ISSUE 
AVAILABILTY OF SYSTEM INCREASES 



Read throughput 



How t oachieve replicaiton

Single leader replicaiton 

every write request go to leader and leader will replicate the data to the follower nodes 

user updated profile 

leader is updated 
leader returns status ok to CLIENT 


LEADER  RELICATED TO FOLLOWER 
FOLLOWER UPDATES PROFILE 
FOLLOWER UPDATES REUDWITH STUS TASK IS DONE 

the operation is an async  op
conframtion is done to the user  



there can also be a syc operation 


all followers must confirm  so that server and user are updated 


this is slow .

Advantages of sync 

followers are always updated 
EVN IF OUR LEADER FAILS ITS EASY TO MIGRATE OR TO UPDATE FOLOWER TO LEADER 



DISVATAGE 

LARGE RESPOSNSE TIME 

BLOCK RESOURCE 
IMPRACTICAL


AASYC 


ADVANTAGE 

NO BLOCKED RESOURCE 
FAST 


DISDVATNAGE 

MISMATCHED DATA 


hOW T OADD A NEW FOLLOWER 
CREATE SNAPSHOT FRROM LEADER 
3.34







Multi leader application


        Imagine a data centre 
        DS1 and DS2 


        Each data centre has their leader and hteir followers 

        DS1 HAS L1 AND F1 


        REGUEST FROM  USER WILL GO TO   LEADER FIRST AND HTE LEADER WILL UPDAE T THE FOLLOWERS 

        AND THEN THE LEADER WILL UPDATE THE OTHER LEADERS  ALTER  AND HTE LEADERS WILL UPDATE THEIR FOLLOWERS 


        Leader always communicate with their followers  and other leader nodes 
        we can perform collborative requests 
        eg google docs 

                In google docs you add users 
                each user ahs access to the  google file .
                Is it possible that hte files each user has   is another    leaders domain and after a change request is made to the leader to update the     file . 


                one request will not break a single resource 

                For orders in in an ecommerce  cart to checkout 

                if an order is placed how do we prevent the same order from happening twice 


                Each order can have a unique id so that if sent again  it  is blockes

                each order  locks the   inventory and other resources preventing    operations from eing done on the order 



                What if we had replicaiton in this case such that order goes to one database    that  is multi leavel  eladers    

                and hteohter goes to the other one  . 

                THis wil need intense scronisation of dtabase changes   or we can split the inventory such  that the         database one has half     the inventory and database 2 has the rest half of the inventory 


                User wnats to rename 
                two users
                each user rename 
                leader updates the  users 



                hOW TO REOCNCILE CHANGES WHEN WORKING WIHT TWO DIFFERENT LEADERS 


                Lat to write wins 

                eg in google docs 

                the last person to write     changes are  saved as the master changes and all leaders are updated 


                2. Replica   with higher id wins 



                3. In git  merge conflicts 

                  When  user is given the changes and the conflicts nad the user updates it 




LEADERLESS APPLICATION

        uSER 
        Databases  Nodes
            D1
            D2
            D3
User makes a request 
UPDATE d1 ,d2,d3
then back to user 

problem  
Dow we wait untill all the db are updated ?
What if there si snaother user trying to access the same DB?



QUOREM
n=3
r= n/2
w= n/2


When we get an answer from more than half of the nodes  THEN  WE CAN GO ON  T=WTH ANOTHER REQUEST AND HTE REST OF THE OPERATION BECOMES  AN ASC OPERATION 

we will get back hte response 



Partition

Answers the question

What if the data is so huge that we can not have it in one database 
What is the time to search is so huge that it affects our performance of hte database 


Do partiioning of data 

split data 
replicte the particion data 

Eg In a prticular node we will stre  100 0000 records and same amount in the ohter record 


COnditon for partitioning ususllly is when partitoning hte data 
--
If node1 + node2 it should give us the entire     db  reocrds 
Data should be eqully distributes 
            Protect the system from geting overloaded or underutilised 


            Users keys 
            user1
            user2
            ...
            100 0000


            Partion1
            userID from 1 to 50000

            partion2 

            50 0000 - 100 000


                    What if users are from different regions 
                            P1 
                            100 REQUESTS PER SECOND 

                            P2
                            10 000 REQUESTS PER SECOND
                            P2 BECOMES HOTSPOT
                            HOTSPOT LEADES TO NODE FILURE 


                            FOR EVERY REQUEST   ATTACH   TO TIMESTAMP 


            Partitoning  value based on hash value of key 
            



            How to solve issue of hotspot in local DB
            Products 
            name
            color 
            price
            material 

            price ususly is ranfe so it can not be an index

            Create indexes based on  color ,name ,material 
            create a seondary index 
            So if user queries  to get a product 



            If user tries to search for a cerain material directl y 
            we do not go to the hugetable instead we go to index 
            maintained for material
            This is how we manag query to find out if we have the data or not  and if we do where is hte data 


            This is how we solve in local db and 




    Partion by secondary index 
      Maintain secondary Index in each partion
      Cassandra 
      Elastic search 


      Eg
      in partion 1 
      we can have index of prodcut car colors 

       eg
       we can have 
       blue  and the id 102.22
       yellow and the id is 103.34


       In partion2 
       grey and the id 105.33
       black and the id 102.66

       so when we want to adda new prodcut eg silver color 
       we scan the partion indexes and we see the partion that do not have the product and we add it 


        Drawback 
        If partion does not have any valeie we still ahve to send a rquest to htat system 

        How do we solve thsi 


        Having common Global lindex 
        So instead of having indexes in each system we have common global indexes 


        so the index  

        eg

        car
        color
        bleu =101 =p1
        green = 102= p3

        and whenwant to add a new car we chck in the gloab lindexes where to add and then we addd to that partion 




CAP THEOREM

consistiency 
availabilty
partion tolerance

captherorem states that we can only provide two of he above 


consistency 
what does it stand for 
provide latest inforation 
eg  When user makes an update 
update has to be doe ina lla partions and only and only then will we update the    user
    


Availability 
always respond toevery request




Partion tolerance 
partion -- We need to divide the data 
Tolrearance  --- 




CA
Consistenct and AVAILABILTY 
One database
Single node


CP 
sonsistency and partion 
trade off availabilty



AP
availabilty 
two nodes 
apartion tolearance is wehere one node does not have the  latest data 


Cap theorem w e have to do some  tradeoff  to see the data 


            



















