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




