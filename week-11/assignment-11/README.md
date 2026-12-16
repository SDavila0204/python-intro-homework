project title: Final Project CTD 

API used: Rest Countries IP API

How to install and run the program: 

begin by installing any dependencies needed (only if you don't already have them), set up the API key, and run the
script to begin with CLI interactions 

Description of CLI: 

Simple CLI interactions asking the user between three choices (if they want to 
look up an IP address, make a graph, or leave). If user chooses an IP and it is in the database, it will present 
the user information on the IP. If they choose 2, it will exit the program.


Visualization:

The plot_ip_countries function summarizes session lookup activity by counting how many IP records 
map to each country (using "Unknown" if missing). It builds a 9x5 inch matplotlib 
vertical bar chart with "Country" on the x-axis, "Number of IP Addresses" on the y-axis, and integer 
y-axis ticks. Finally, it calls plt.tight_layout() to prevent clipped 
labels and exports the figure at 300 DPI to ip_country_distribution.png before closing the figure to free memory.
I chose the bar chart because it was the one that made the most sense when it came to the information
presented. It showed the country of the IP with the number of IP addresses from that location.

Demo link (youtube link to unlisted video):

https://youtu.be/1O389fUH1yI?si=w4SeTaOiEaMD38Cm

