
claim_id = "claim1"
member_id = "M0012" #fake insurance number
billed_cents = 15_000 #in cent (~$150)

if billed_cents >= 500_000:  
    status = "pending_review" #a large bill goes to a person
else:
        status = "approved"

print(f"{claim_id} for {member_id}: ${billed_cents / 100:.2f} is {status}")    
