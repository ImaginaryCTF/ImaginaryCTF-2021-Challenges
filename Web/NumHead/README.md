# NumHead

**Category:** Web
**Difficulty:** Medium
**Author:** 0x6F72656F73

## Description

Roo just learned python and decided to make a guessing game. Rumor has it getting 1000 imaginary points gives an imaginary flag...

## Distribution

- link
- Full source

## Deploy notes

- change flag in flag.txt
- Run app.py in the root folder

## Solution

- Get a session from `/user/new-token`, Generate 10 random headers and send them increasing by one to `/user/nothing-here`, get the flag from `/admin/flag`.
----------
for admins:
If you look at `crud.get_flag`, you can see that you need at least 1000 imaginary points to get the flag. You can get points in two ways: playing the guessing game at `/user/guess` and either getting 0 or 1 imaginary points for winning, or correctly exploiting the vuln at `/user/nothing-here`. Since the former isn't possible for many reasons, we're left with exploiting the vuln:

Notice in `crud.validate_attempt` it checks in ur session for how many "discoveries" you have. what's a discovery? looking at `crud.create_session`, its all the headers in the request you sent in when you asked for a token in `/user/new-token`. Going back to `validate_attempt`, it checks if the length of the db's session discoveries is longer than the length of the headers you sent in the request. If it is, you passed that check. In summary that check just makes sure the sum length of ur headers is 1 greater than the current on in the db. The next thing it does is it *very fancily* checks if the db's session discoveries has any differences with what you sent. It removes duplicates between them both, and xors them. it then goes to `crud._submit_attempt`. If there is no difference, hence the `next(iter(discovery))`, it will say return saying 'requests were the same' since the xor returned an empty set. However if there is a difference, a new header was added. You then get 100 more imaginary points. So the solution is to send 10 random headers, and increase them each time. the most basic approach would be send `header 1`, then `header 1` + `header 2`, all the way to ...header 10. then when you go to `/admin/flag`, you'll get the flag since u sent 10 unique headers

solve in [solve](solve/) (`python3 -m solve.solver`)
