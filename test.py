
def make_claim(claim_id, member_id, procedure_code, billed_cents):
      return {"id" : claim_id, "member_id" : member_id, "procedure_code" : procedure_code, 
             "billed_cents" : billed_cents, "status" : "submitted"}

def decide(claim):
    if claim["billed_cents"] >= 500_000:
          return "pending review"
    else: 
          return "approved"

claim = make_claim ("claim1", "M0012", "45", 15_000) #claim_id, member_id, procedure_no, amount
claim["status"] = decide(claim)
print(f"{claim}")