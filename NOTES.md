-------------------------------------------------------------------------------------------------------------------------------------------------------------------------
** Changes made in 'lead_router.py'
-------------------------------------------------------------------------------------------------------------------------------------------------------------------------

1. The line open(log_path,"w") will open the file directly in write mode. When we make a change write mode will directly change the existing file. Suppose if the program crashed while processing, then previous good one would also be lost. So, I created new CSV, made changes into it and final file is replaced only after the new file is written successfully with os.replace(temp_path, log_path).

2. Also the log was opened and never closed. Because of this file could remain open longer than necessary and data might not be written properly if something was wrong. So, I added with, which makes python automatically close the file when writing is done.

3. At first code was like for i in range(len(leads)). But what if leads are not valid and passed None? Then len(leads) will crash. So, I changed it to if not isinstance(leads list): leads = []. Here, if invalid input like None is passed, it is treated as empty list and function finishes without crashing.

4. The code previously written assuming every item inside lead was a proper dictionary. What if list has something like none? Then program might treat value like a dictionary and could crash. So, I added a pre check like if not isinstance(lead,dict): continue. This will skip non valid leads and continue only with valid ones.

5. The code was written only if every lead has every value. like row = [lead["name"], lead["email"],....]. Square brackets require those eys to exist. There can be cases where lead don't have role which might lead to KeyError: 'role'. So I changed it to row = [lead.get("name", ""),lead.get("email", ""),...]. This .get() provides a safe default value of "" when field is missing.

6. The router assumed classification would always be a dictionary containing those values. It was coded like classification["category"]. What if the result like none was returned? So, i changed it to if not isinstance(classification, dict):
    classification = {
        "category": "General Inquiry",
        "confidence": 0.0,
    }
This basically adds a safe fallback to return.

7. The code assumed every row had at least four values. If a malformed row looked like ["test", "test@gmail.com"], then we are calling row[3], it will create index error. So, I added a safe fall back to treat blank or invalid categories as general inquiry and a condition if not isinstance(row, (list, tuple)) or len(row) < 4: continue.

8. Previously, the code was like counts[category] += 1. But at the start count is empty as it was stated as {}. And suppose when the first category is "corporate training", python tries to increase value that doesn't even exist which causes KeyError. So, I change it to counts[category] = counts.get(category, 0) + 1. It basically starts with 0 and add 1. So the first "Corporate Training" becomes: {"Corporate Training": 1}; next one becomes {"Corporate Training": 2}.

-------------------------------------------------------------------------------------------------------------------------------------------------------------------------
** Edge cases handled
-------------------------------------------------------------------------------------------------------------------------------------------------------------------------

1. I handled the case where raw_rows is None. Normally the function expects a list, but if None is passed, the loop would crash. So I added a check to return an empty list instead.

2. I handled the case where one item inside raw_rows is not a string, for example None. Otherwise the code would try to call .strip() on it and crash. So I just skip anything that is not a string.

3. In notifier.py, I handled the case where leads itself is None. Since the function normally expects a list, looping through None would crash. So I treat it like an empty list and return zero sent and no failed emails.

4. I also handled bad items inside the leads list. If one item is not a dictionary, I skip it instead of trying to read an email from it.

5. I handled leads where the email is missing or blank. In that case, I just skip that lead instead of trying to send something with an invalid email.

6. I handled the case where send_fn throws an exception instead of simply returning False. I catch that exception and treat it like a failed attempt, so the retry logic can still continue.

7. In the classifier, I handled responses where the JSON is not returned cleanly by itself. Sometimes there can be extra text or markdown around it, so I extract the JSON part before parsing it.

8. I also handled bad classifier responses like truncated JSON, invalid categories, or confidence values outside the valid range. In those cases, I retry once, and if both attempts fail, I return General Inquiry with confidence 0.0.

9. In summarize(), I handled malformed rows too. If a row is too short, I skip it. If the category is blank or invalid, I use General Inquiry instead.

-------------------------------------------------------------------------------------------------------------------------------------------------------------------------
** Might improve this with more time
-------------------------------------------------------------------------------------------------------------------------------------------------------------------------

With more time, I would add more automated tests for malformed inputs, retry failures, rate limiting, and file-writing failures. This would make it easier to catch edge cases early and give more confidence that the pipeline behaves correctly even when unexpected inputs or failures happen.

