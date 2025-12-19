README

To use microservice, must set the endpoint in the app correctly for printing, which will be http://<host>:<port_number>/api/, which is declared in the config file. 

In the config file, you must also enter the correct bluetooth address for the connection to the Brother PT-P710BT printer and the correct bluetooth channel. By default, the bluetooth
channel is generally 1.

On Windows to get the bluetooth address, you must pair the printer with the computer you are running the microservice on and don't worry if it states that the printer is not connected or 
the driver is not available. You then must download the driver of the brother website for that printer and select whichever operating system you are using. After that, you follow the
instructions to install the driver and if you haven't already, you must turn the printer on. Then you go to device manager and select the bluetooth connection to this printer from the 
list. After clicking on the bluetooth connection from the list, you navigate to the details tab and select the property, bluetooth device address from the dropdown bar. This is now the
value that you enter in your config file in this microservice, however in the config file you enter this value as string, where there is a colon between every 2 characters in the address.