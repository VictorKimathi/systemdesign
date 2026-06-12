System  design payment gateway

Ecommerce is made   possible by payment gateway
No downtime 
consistency  IS KEY 


==========================

Order = merchant website eg amazon == > PAyment form

Payment form is provided by payament gateway eg mpesa or payhero or paystack or 

Payment gateway has to adhere to many rules eg 
PCI 
    --Payment Card Industry
DSS
        --


        combinaiton of two means 
        The term is most commonly used in reference to PCI DSS (Payment Card Industry Data Security Standard). This is a strict set of global security rules created by major credit card companies (Visa, Mastercard, American Express, Discover, and JCB)





Payment gateway can forward the request to  advanced verififcation checks  to check for fraud detection



Card holder inforamtion  are then transfered from payment gateway to the Acquiring  abnk 




Acquiring bank 
Bank that processes payments ion behalf of hte  merchant 

Payment seervice brovider 
third party compnetnts  resposble for assisting bisiiness manageing payamnts 
reconscialtion 
risk management 
even  ordermanagemtn
psp 


Input card inforamtion 

THE    acquiring bank 
  performs baisc validaion 
  ROute the request to the card holder issuing bank for approval 



Cussomer bank reeceive the     request and responsds by approving or disapparoving the request 
CUSOTMER BANK CHECKS 
does the card holder ahve enough money 
is the payment information valid

custoemr bank ---- transaction ----  merchant bank account ---payment gatewya ---  merchant website 





What are the requirements of hte ssytem 


FUnctional requirements 
scope of the system 
Non funcutional requirements 




What kind of payment system are we building 

Most common way is to buidl a psp 
LIKE STRIPE OF PAYPAL 
UED FOR ONLINE STORE 



PSPS MONVES MONEY FROM MERCHANT ACCOUNT   TO CUSTOEMR ACCOUNT 


tHERE IS ANOTHER WAY 

CONNECT TO BANK     WITHOUT A PSP 
UNCOMMO
COMPLY TO STANDARDS AND REGURATIONS 
KYC
PC1 DSS


USING PSP     MEANS WE DONOTAHVE  TO STORE CARD DATA IN OUR SSYTEM

PAYMENT SYSTEM      INTERAC WITH A LOT OF OTHER SYSTEMS 

they may fail 




System requiremnts 
Needs to move money from account a to  to b 


makes sytem reliable 


Technical concept 
REDUCNACY



bUILD A PAYMENTS SYTEM FOR ONLINE STORE

pLAE ORDER
PAYMENT EVENT ]PAYEMNTS SERVICE 
STORE PAYMENT EVENT  IN DB
CALL PSP 
PROCIVE AMOUNT AND CURRECY 
APYAMENT DETAILS ARE COLLECTED 
USE PAGE COPROVDED BY PSSP 
BUILD PAYMENT INFORAMTION OURSELVES 
MEANS WE HAVE TOS TORE PAYMETN INFORAMTION 
THE COMMON PAY IS  TO COLLECT VIA PAYMENT  PAGE  COMPLICAE PROESS 

FRONTPAGE OF PSP
PSPS PROCESS PAYMENT 
PSP SENDS CARD DETAIS TO BANKS OR CARD SCHEMS 

CORDIANTOR SERCIDE UPDATED WALLET 

INORDER TO KEEP TRACK  OF ACCOUNT BALANCE OF AMRERCHANT WE USE THE WALELT 
uPDATEINFORAMTION OF THE WALLET IS TORED IN THE DATABASE 


Payment service updated ledger 
Ledger service updates new information to the database 




Asynchronous communication 

SERVCICE DOES NOT WAIT FOR THE RESPONSE 





SYNCHRONOUS COMMUNCIATION 
NOT TOLERANT TO BIG FAILURES 
NOT TOLERANT TO BIG LATENCIES 



WE WANT TO AVOID TIGHT COUPLING  




service a nd then service b


service  A there are many request    coming from it  

lets store this requestin a message queue eg kafka 
 then processthe request one by one 



 Kafka is used by 7 out of 10 banks 




 Asynchronous communicaiton si ued
 tolerant to failure 


 toreant to big latencies 


 Deliang with payment failures 
ssytem failures 
network and server  failures 

posison erros 
 when inbound message cannot be procesed 


 funcitonal bugs 
 not technical erros but results are invalid 




 In paymnet service there a lot of system involved hta need to communicate with teach other inorder to complete a atransation

 to gurrantee a message is recieved we can use   a message queue eg apache akafak

 can kafka fail

its resposbility of consuer t omark the message as seen or consumed 
when the message issuccessfully processed





dealing iwht transient failures 

sometimes inorder to complete a transation  weneed to gets ome information from a service   eg risk checkservice at htat ime it does not make sense t ouse a amessage wqueue 



How ot deal with transient erors 
 temporary, self-correcting failures like momentary network disconnects or busy servers. You treat them byimplementing specific resilience patterns—primarily intelligent retries with exponential back-off, circuit breakers, and idempotent ,rolbakck retries timeouts 


strategies 
Immediate retry 
Fixed Intervals of time 



Advaced retry strategies 
exponetial abak off algorithimn

Adding an elelement of randomness

Timeout 
when time to respond is to high  



order palcement failed 
timeout is experieced  you can not know hat happened in the backend 
What happens when customer retires  again

concept of indepotency
How big should we set the timeout 



Paymetn service 
fraud check service 


we can have fallbakc  value 

compromise between risk and keeping  cusomers      availble 


what todo if fallbakc is not visble 

Dealing with persistent fialures

cancel reuest 
error persit  because request is not compactible between the sender nad the request
no matter how mcuh you retry     


save this merrors poison   messages 
SAVE THEM IN A DEAD LETTER QUUEU 
eRROR MAY PERSIST  WHEN ONE OF THE SERVICE IS DONE BECAUSE OF A PARICUALR PROBLEM

IF A PAYEMNT REQUEST FAILES DUE T OA NETWORK ERROR 

INDEPTOENCY

NO EFFECT IF IT S CALLED MORE THANONCE SUING SAME INFORMATION
hOW T OAVOID       DUPLICATE  

INDEPOTENT KEY]
ADD INDEPOTENT KEY TO HEADER 
WHEN RECIVING SERVER GET  THE  RECINVEING UUIND IT KNOWS IT S A  RETRY
IT  TRIES TO INSERT THE KEY  IF KEY EXIST IT WILL FAIL  
IF SERVER ECEIVES TEH REQUESTS WITH THE SAME INDEPTENCY KEY IT RETURNS  429 
TO MANY REQUESTS 

rEPLICATION



DISTRIBUTED SYSTEM  CAN BE DESIGNED TO ALLOW THEM TO CONTNUE FUCIONIG EVEN IF ONE OR MORE COMPNENTS FAIL

sCALABILITY
SCALE UP AND DOWN
ALLOW SSYTEM TO HANDLE INCREASED AND DECRESASED WORK LOADS 


Encryption for data in transit 


read consitency elvels 
read one replica 
read quorom
read all replicas 


wirte consitency levels 
commit to one relica 
commiut to one quotrom 
commit to allreplcas 




encrypition for data at rest and data at transit 


OSI MODEL 
APPLCIAION
PRESENTATION
SESSION
TRANSOPORT
NETWORK 
DATA LINK
PHYSICAL


VPN
TLS PROTOCOL


TLS IS NOT SSL
HIGH LEVEL 

https 




protects data that is transimited  over network 


protect data 
encryption at rest 
ecryion in transit 
OSI MODEL 
APPLCIAION
PRESENTATION
SESSION
TRANSOPORT
NETWORK 
DATA LINK
PHYSICAL


VPN
TLS PROTOCOL


TLS IS NOT SSL
HIGH LEVEL 

https 



access control


software vulnerabilites 
backup data 

Uing uncommon passwords 
you can use rainbow table 
long complex passowrds that are diffcualt to get 



data integrity contrstians 


data integrit monitoring 

any hcanges have been made to vulnerable  data 
cryptographic check sum 
recalucalte check sum of hte data 
 if we detect chanes we can genrate alert 
 this process can be  much more   intsive 



 for payments sytem 

 reliabilty 
 faultoreace are   key
 





