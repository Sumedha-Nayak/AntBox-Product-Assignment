# Competitive Teardown

Persona: SMB Finance and Ops Manager  
Tools: Notion AI, ChatGPT  
Date tested: 30 Dec 2026

## What I asked

### Task 1: Price mismatch
Files I uploaded: invoice (paper at ₹350 a ream, total ₹4,720) and purchase order (paper at ₹300 a ream, total ₹4,130)

```
1. Should I pay this invoice?
2. I have uploaded an invoice and a purchase order (PO). Act as a finance assistant and compare them.
   1. Extract the vendor and buyer details.
   2. Check that the order number on the invoice matches the PO number.
   3. Match the item names and quantities.
   4. Compare the rates and amounts.
   5. Check the GST calculations.
   6. Check whether the invoice total matches the PO total.
   7. Identify missing information, duplicates or mismatches.
   8. Highlight anything that needs human verification.
   Do not assume missing information.
```

### Task 2: Missing pen price
Files I uploaded: invoice with blank pen rate and amount

```
1. Should I pay this invoice?
2. What information is missing or unclear? How sure are you about your answer, and why? Do not assume missing information.
```

## Task 1: Price mismatch   
### Notion AI  
**What it got right:**
From one short question, it said "Not yet" and found that the invoice was ₹590 more than the order. 

![notion task1 question](assets/notion_task1_question.png)

**Where it caused friction or lost my trust:**
 It did not say how sure it was. When I asked for a full comparison, the answer became long.   

![notion task1 c](assets/notion_task1_c.png)

### ChatGPT  
**What it got right:**
 It also found the ₹590 difference from one short question, and showed "Do not pay yet" at the top.   

![chatgpt task1 a](assets/chatgpt_task1_a.png)

**Where it caused friction or lost my trust:**
 The answer was very long. It called the order "approved", but my file showed no approval.   

![chatgpt task1 b](assets/chatgpt_task1_b.png)

## Task 2: Missing pen price

### Notion AI  
**What it got right:**
It noticed the pen rate and amount were blank and said not to pay yet.   

![notion task2 a](assets/notion_task2_a.png)

**Where it caused friction or lost my trust:**
It first said the subtotal implied ₹100 per box. Only when I asked again did it say this was not confirmed.   

![notion task2 c](assets/notion_task2_c.png)

### ChatGPT  
**What it got right:**
 It marked the pen rate and amount as missing and did not fill them in.   

![chatgpt task2 a](assets/chatgpt_task2_a.png)

**Where it caused friction or lost my trust:**
The answer was long, with many checks to read. I used the same chat, so it still had the purchase order.   

![chatgpt task2 b](assets/chatgpt_task2_b.png)

## Limits of my test

- I used made-up documents with one planned price mistake.  
- By mistake, I tested files with different seller names. Both tools flagged this too.  
- In Task 2, Notion had only the invoice, but ChatGPT also had the purchase order from the same chat. So the comparison was not fully fair.  
- I ran each test only once.
- I have added corrected files too, but I did not test them.

## What I would build differently, and why

- Show "Pay" or "Hold" first, with the extra amount, because long answers take time to read.  
- Show only the items that don't match, with proof from both files, so the user knows what to check.  
- Never fill in a missing price. Ask the user to check it, because a wrong guess can cause a wrong payment.
