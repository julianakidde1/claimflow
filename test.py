#----eligibility ---
MEMBERS = {
    "M0001": {"deductible left" : 5_000},    #deductible: how much they still pay themselves this year
    "M0013": {"deductible left" : 0}
}
NO_ANSWER = ["M0004"] #for when the membership service is down 

def check_member(member_id):
    if member_id in NO_ANSWER: 
        return "unknown"
    if member_id in MEMBERS:
        return "active"
    return "not a member"
    
#--pricing ---
PRICES = {
    "99999" : 12_000, #an office visit
    "55555" : 8_500, #physical therapy
    "33333" : 1_800_000  #a new knee
}

def find_price(claim):
    procedure_code = claim["procedure_code"]
    if procedure_code not in PRICES:
        return NONE
    return min(claim["billed_cents"], PRICES["code"]) #the clinic sometimes bills higher


#--- claim ----
def make_claim(claim_id, member_id, procedure_code, billed_cents):
      return {"id" : claim_id, "member_id" : member_id, "procedure_code" : procedure_code, 
             "billed_cents" : billed_cents, "status" : "submitted"}

def decide(claim):
    member_status = check_member(claim["member_id"])
    if member_status == "unknown":
         return "pending review"
    if member_status == "not a member":
         return "denied"
    
    allowed_price = find_price(claim)
    if allowed_price == None: 
        return "denied"
    
    if claim["billed_cents"] >= 500_000:
          return "pending review"
    else: 
          return "approved"

claims = [make_claim("c1", "M0013", "99999", 15_000), # an ordinary visit
    make_claim("c2", "M0001", "55555", 15_000), # something the plan doesn't cover
    make_claim("c3", "M0002", "99999", 15_000), # not a member
    make_claim("c4", "M0004", "99999", 15_000)] # we can't find out

for claim in claims: 
      claim["status"] = decide(claim)
      print(f"{claim["id"]}, {claim["member_id"]}, {claim["status"]}")
