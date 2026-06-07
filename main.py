slen_dict={
    "idk":"I don't know",
    "idc":"I don't care",
    "jk":"Just kiting",
    "asap":"As soon as possible"
}
while True:
    q=input("what do you want to know?").lower()
    if q in slen_dict:
        print(slen_dict[q])
    else:
        print("i don't know this word:(")
