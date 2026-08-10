raw_tickets = [ 
{"ticket_id": "TCK001", "movie": "Avengers: Endgame", "price": 120000, "seat": "A12", "status": 
"booked"}, 
{"ticket_id": " tck002 ", "movie": "Spider-man: No Way Home", "price": 150000, "seat": "B05", "status": 
"available"}, 
{"ticket_id": "TCK003", "movie": "The Batman", "price": 130000, "seat": "C08", "status": "booked"}, 
{"ticket_id": "TCK004", "movie": "Superman: Legacy", "price": 140000, "seat": "D10", "status": 
"cancelled"}, 
{"ticket_id": "TCn005", "movie": "Ironman: Rise of Technovore", "price": 160000, "seat": "E15", "status": 
"booked"} 
] 

def clean_and_validate_tickets(raw):
    for ticket in raw:
        ticket["ticket_id"] =  ticket["ticket_id"].strip().upper()
        if ticket["ticket_id"] !=  ticket["ticket_id"].startswith("TCK"):
            raw.remove(ticket)
            return raw
    return raw
raw_tickets = clean_and_validate_tickets(raw_tickets)

for t in raw_tickets:
    print(t)
def search_tickets(price_tikets, raw, status):
    search_ticket = []
    for t in raw:
        if t["price"] <= price_tikets and t["status"] == status:
           search_ticket.append(t)
    return search_ticket
                
    

search_tickets = search_tickets(160000,raw_tickets,"booked" )
print(search_tickets)
             

            
