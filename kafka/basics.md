We have tight coupling between services such  as whn one service crashes the entiressystem crashes 
In a microservice ssytem 
This is because system services aredependednt on each ohter 
they wait on each other 
one slow service slows the whole applciation 


What if we redesigned system   like orders  flowed in an ecommerce like a conveyor belt 


order service hnds an evnt t okafak syaing an roder was made 

 and then leavs request 


 PRODUCERS 

 kafka
 orders  in topics 

 Enineer decides what topic to create based on applciaiotn needs simmilar to creating a database schema 

 consumers 
 micorservices htat aresubsribed towards hat topic 
 notifiaction

 for example 
 new event appears inside a topic that a producer created 
 consumers that subscribed t othat event  get notified by kafka that htere is  new event 


 orders topic 
 gets event 
 notifaction microservice  gets hte evetn and genreate email

 Inventory service updaes product stock 
 Generame w invenory invoice 



 Kafak enables  chainrealctions and   also realtime       dashboards 



 How does kafak achive scalable performace 


 Partitions 

 Consumer groups 


 data is tored in kafak servers called  Kafka broker 


 Data is persitent in disk 





 EXAMPLE 
 sTART KAFKA LOCALLY
 USE PYTHON T OBUILD  A SMALL APP
 iMPLIMENT PRODUCER 
 IMPLIMNET CONSUMER 




sTART KAFAK AS A DOCKER CONTAINER 



kAFKA HAS BROKERS 
BROERS STORE AND MANAGE TOPICS 
KAFAKA BROEKR HAS A CLUSTER OF NODES 


BROKER 
SORE ANS SERVE DATA 
CONTROLLER 
MANAGE CLUSTER CONFUGURAITON




we are  simulaitng a food deliveryin  
