
def make_claim(claim_id, member_id, procedure_code, billed_cents):
      return {"id" : claim_id, "member_id" : member_id, "procedure_code" : procedure_code, 
             "billed_cents" : billed_cents, "status" : "submitted"}

def decide(claim):
    if claim["billed_cents"] >= 500_000:
          return "pending review"
    else: 
          return "approved"

claims = [make_claim("c1", "M0013", "99213", 15_000), # an ordinary visit
    make_claim("c2", "M0001", "55555", 15_000), # something the plan doesn'tcover
    make_claim("c3", "M0002", "99213", 15_000), # not a member
    make_claim("c4", "M0004", "99213", 15_000)] # we can't find out

for claim in claims: 
      claim["status"] = decide(claim)
      print(f"{claim["id"]}, {claim["member_id"]}, {claim["status"]}")