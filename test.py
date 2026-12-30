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

print(MEMBERS["M0001"])
print(MEMBERS["M0001"]["deductible left"])


#--- claim ----
def make_claim(claim_id, member_id, procedure_code, billed_cents):
      return {"id" : claim_id, "member_id" : member_id, "procedure_code" : procedure_code, 
             "billed_cents" : billed_cents, "status" : "submitted"}

def decide(claim):
    answer = check_member(claim["member_id"])
    if answer == "unknown":
         return "pending review"
    if answer == "not a member":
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
