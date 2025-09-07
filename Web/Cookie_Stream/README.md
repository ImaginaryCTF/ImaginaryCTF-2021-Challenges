# Cookie Stream
**Category:** Web
**Difficulty:** Medium
**Author:** Eth007

## Description

Cookie streaming service? Naaaaaaah. Password protected Rickroll as a Service? YAAAAAAAAAAAAAAAAAAAAAAAAAAAASSSSSSSSSSS!

## Distribution

- `app.py`

## Deploy notes

- Run `app.py` with everything in the server directory.

## Solution

The admin user's password hash is not easily crackable, but the user `just_a_normal_user`'s password is simply `password`, according to crackstation or Google. So, we are able to log in with the credentials `just_a_normal_user:password`. We notice that the cookies are encrypted with AES CTR, which is a stream cipher. Furthermore, the key is reused for every user, with the nonce controlled by the user. So, all we need to do is xor the last 32 characters of the cookie we get by logging in with our credentials with the string `just_a_normal_user`, then xor it with `admin` to get the admin cookie. After that we just append this to the first 16 characters of the old cookie. We can now visit `/home` with our new cookie to get the flag. CyberChef solution (after the nonce has been removed):

https://gchq.github.io/CyberChef/#recipe=Unescape_string()XOR(%7B'option':'Hex','string':'INSERT%20NORMAL%20USER%20COOKIE'%7D,'Standard',false)XOR(%7B'option':'UTF8','string':'just_a_normal_user'%7D,'Standard',false)To_Hex('Space',0)Find_/_Replace(%7B'option':'Regex','string':'%20'%7D,'',true,false,true,false)&input=YWRtaW5ceDBiXHgwYlx4MGJceDBiXHgwYlx4MGJceDBiXHgwYlx4MGJceDBiXHgwYg
