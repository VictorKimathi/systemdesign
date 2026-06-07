SYNC
request
output for system to keep working immediate


ASYC
request
REQUIREMNET  IS COMPLETED IN ABACKGROUND  PROCESS
NO OUTPUT IMMEDATELY



When  we buy a product == purchased === 
        1. SEND EMAIL
        2. Update Inventory 
        3. Inform our delivery partner 
        

Update invetory  need  to be done immediately as up to date inventory is requred by other users =- sync operation

SEND EMAIL AND INFORM DELEIVEY PARTNER   IS ASYNC OPERATION IT DOES NOT HAVE TO HAPPEN IMEDIATELY



SYNC 
FINACIAL OPERARION
SECURITY
DEPENDECY



ASYNC  OPERAIRRION
fire and forgert
Free and forgert
broad casting 
   streaming matches
   email 
   sms
   otp there is a timer and in taht tiem rssytem handles request in asyc manner
   communicateion



   order 
   we have to send email 



Producer /publishers
Put request in message Queue 

consumers /suscribers
Taking request from message queue are consumers 


Producer ======>  Message Queue ====== >  COnsumers 



Qualities of Message Queue 

    Hold request 
    Communicate with servers 
    Handle fail calls 
    Handle load given to third parties 


How to send the request to server 

        FIFO 
            strct order approach 
            Ig we are processing requests 
            eg 

            in message queue we have r1,r2,r3,r4
            and r1,r2, succeeds 
            r3 fails 
            r4 is not procees


        Unordered queue 
           all requests are handled   
           if on e fails we jump to the next request 


        Priority queue 
            cleint asserts priorit to every call
            higher priority calls  are served 



    Pull based request 
            Data in queue 
              5,4,3,2,1
               Consumer will decide when they want  the reqqueest 
            eg consumer is working on another taks and hwen they are free they can  call pull from message queue 


    Push based request 

            Publisher decides when they want a message in a queue uto be ahdnled 




    PUB-SUB model


    WE HAVE MULTIPLE PUBLISHERS AND SUSBCRIBERS 


    P1 , P2 AND   S1  ,S2

    Publisher 


Factors affecting pub sub

Message order 
  Priority order 
  Async 

Message Consumed 
    Random

Possion Message 
    Message 




    DLQ
    DEAD LATER QUEUE 
    IF A REQUEST IN QUEUE FAIELD THE REQUEST IS HANLDED BY ANOTEHR     QUEUE  DLQ



Duplicacy
When a process is done it should be deleted eg if a rehg is  doen a to s1  then itshould be bdeleted andnot be habdled by s2 
 waht is the request contained      faulty inforation
 




 Usecaseof message queueu 

Async operations 
Decoupling analytincs 
Load balancing apps 
Deffered systems 
Sheduled proceeses

Do them later reports 



 avoid using message queue 

 REAL TIME  APPS 
 We need some acknoledgements 


 





   