


we have a lot of systems in our daily life 

digestive 
circulatory system


this are prebuilt 


but we canbuild  new systems 



based on requirements 



.....

System
There a lot of compionets 
components are working to solve a usecase

....
design 




.....

Requirement 

create an Alien bank

Cash counter 
casheeer in cashbcounter 
MULTIPLE CUSTOMERS 
COUNTER 
WITHDRAW DEPOST
RECIPT 

.....


iSSUE 1

            PROCESS IS SLOW 

            CASHEER IS TAKING TOO LONG 


            .......

            SYSTEM FROM CAHER 


            CASHEER TAKES TIME TO UNDERSTNAD REQQUIREMENT 

            Casheer manually count cash 

            prepare receipt 


            ....
            How toimprove 
            TRAIN TO COUNT FASTER 
            TYPE FASTER IMPROVE TYPING SPEED


            WE AE IMPROVING SKILLS OF THE CASHEER 
            10 MINUTES TO 5 MINUTES IMPROVEMENT 
            50% IMPROVEMENT 

......

Issue 2


    Customer count is increasing 

    ... 
    increase size of desk
    Provide cash counting machine 
    Give form in advance t oall cusomers and intercation  will reduce in advance 
        timing get reduced from  5minutes t o 3 minutes 



......
issue  3 
    Customer  are waiitng time 

    cashier upgraded to max 
    cashier counter -  upgraded to max 




    How  to improve 
    Each customer  has to wait so that money is counted by the cash counter one counter 



    Increase more cash counters to two one more ocunter 




    PROMBLEM HTAT ARISES 
    If  in our system       cusomers  go to counter 1 and the other cusotmers g oto counter  two 

    counter  1    process a certain number of   cusotmers
    counter 2 process also a certian numebr of custoemrs 

    Counter  1  has no way of knowing what counter 2  knows 

    Ifcustomer  o counet one  ever goes to counter 2  he needs to finf the information that was processed in the past by counter 1 




Isssue 4  CENTRALISED DATA 
.....



    From first counter a custmer can aslo withdrawa amount and in the second counter its not updated so the ycan also go and withdrawa the amount in the secound counter 
    THIS CREATES  an issue of   data discrepancy




    How to fix this ---- 

        CENTRALISED DATABASES 

           COUNTER 1 +  COUNTER  2     CONNECTS TO ONE CENTRALISED DATABASE 




......

Issue 4 

            Uder utilsed counter 


            Gate of our bank is near the  counter 1 

            counter 2 is proceesing more cusotmers   than counder  2 


            Under utilsed counter 


            How to solve 
            ...
            Add a middle man who will check how much load each counter is handling 


            Middle man can decide that next cusoer  will go to  each counter 



........




Okay this is  the  scenario 


We have centraliseddatbase serving two counter s and casheers 
cahcounter servers 
person  is  code 


We have midlleman that directs useer to which counter   the requests should go to 
Middlemn is the load balancer 


We have cutomers 
THis cutomers stand for requests 
If this requests are in a queue they can be termed as traffic 


......



Improve our code quality 

DSA 
Remove loop that take  too long in exchage wiht a loop that takes lesser tiem 
LLD


iNCERASE IZE OF OUR TABLe 
Improve the current server 

this is called vertical scaling 


 adding multiple servers 

 horizontal   scaling 


...
hOW TO HANDLE  REQUESTS 

LOAD BALANCER 
CHECK HEALTH OF  SERVER 
DISTRIBUTETHE REQUESTS TO MULTIPLE SERVERS 
Applicaitons we are using 
 youtube 
 x
 whatsapp 


in call of  system we have data 
data is various form text auio image video 
Store data --- databases 



....



First compjnets of system design 

 Databases 
 nosql and sql 


 sql  various kinds 

TABLES 


 nosql various kinds 
 NODES


 .....

Users do ot know how to interact with databases 
That is why we need appliation layer

....

Assume  user  knows ho to interact with database 


...

Applcation layer 
Hide the complexity of dealing with databases 
We create endpoints 


....


Inorder to get some data 
GET  data 


get data rom studybae backend 



Inorder to get data from db get from studybae 


applicaiotn code logic and data separately we need some kind of connection beteen applciaiton code and te database 

we can connect to te database through Ip address http protocol or tcp protocol  



...

iNORDER TO SHOW THE DATABASE WHAT IS JOSN HOW WILL SEND THE DATA     AND HOW TO RECIVE 


json



...

Users do not know how  to   interact with      database 

That is hwy we need client 


we need communication beween clinet code and applicaiton code 

connectin 

tcp http 

Applcaiotn code is exposing  endpoints 

meeaning other client  can alsos use our application code   to get hte data 

For every query we are going to the database 


Every client asks our applicaiton code 
andapplication code asccessthe database 



It takes time to get hte data from the database  .Eg a query that  queries dat from    cerain  number of tables tabeks time . 

Weadd a layer called cahe for freequently accessed data 


....
compnent  1  database 
compnet 2     applcaion code 
compnent 3      clint 
compnent 4      cache 
component 5 loadbalancer 
     check server health and divide requests 

COmpnet   6 Message Queue 
            Eg when ordering something 
            We have to do inventry update 
            We havee to do the delivery 
            we have to do the sms sending messges eg also via email
                    - We can also not wait for all these applcaion to repsond back 
                     
            Do we wait fot all this services to pass  
            Answer is No . 
            


====>     Order  ==== > SMS 

    Solution...

   Order service 
       Create an order 
       Pass the order information  to  smss service and tell it tithis is our ourder inforamtion     pleasesend sms to this person and we free the order service 





Order = ===> Message Queue  ====>   SMS 



mESSAGE QUEUE WILL TAKE CARE OR CALLING THE SMS AND OTHER applcaiton s 
It will take care of retries if they exist 
They will also provide  stauts 



................................Montoring and Logs ....

client  === loadbalancer  === serve 1 , server2  ... database  , ...message queue 

How  to monitor errors 

Monitoring tools 
.............





     




....

what is application
what  type 
data intesive   application or a compute intesive applicaiton

.....


How to fix a system latency issue 

...



Data intesive applicaiton
In data intesive applcation 
  we need to do these operations 
        Store Gather Move Add data 



Issue database response 
Network calls 
Server 


Examples 
  Instagram
  Whatsapp messges 
  Banking transactions 
  Analytics dahboard 
  Log processing system 


Primary goal is to serve data from the database application to client applicaiton faster 


Worries 
How fast can we read teh data 
How safely are we going to store the data 
How many users can use the same applicaiton simultaneously

What is server breaks  database breaks         


how to solve 


Database 
cashing 
Replication
Sharding 
Consistency

These are the terms or the compnents we use 

Instagram feed 
NO math
fetch post 
Show time or relevance 
show images and videos  
Like comments and share 


worries 

Millions f uses are reading adn addig at hte databsse 


hOW DOES INSTAGRAM scale 
MULTIPLE DBS 
Aggressive cahing 
CDNS




Compute Intesive Application


Amount of data is low 
Calculation is heavy
Focus is CPU and GPU 


Examples 
        Simulations 
        video rendering 
        AI and machine learnign applcations 
        cryptography
        Blockchain





Worries 
How fast can we coputer 
Cna we do processes in parrale inorder to show the iuser the images 
How can we reduce the computeation cost 
Cn we use GPU INSTEAD OF cpu
Which is hte best algorithim to use 



Processing is king 
Inorder to create a Simulator  machine 




Application can be both compute intesive and data intesive
How t oknow
check where time is lost 































