def check_url(address):
    if not (address.startswith("https://") or address.startswith("http://")): #so first of all, if it does not start with the protocol...
        return "invalid"  #Then its invalid

    if address.startswith("https://"): #if it starts with the secure protocol
        domain = address[8:] # remove the first 8 character from the domain
    else:
        domain = address[7:] #else the first 7

    if "." not in domain: #if it doesn't have a dot
        return "invalid"  #then invalid

    allowed = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-."  #allowed list

    for char in domain: #for char in domain
        if char not in allowed: #if char isn't in the allow list
            return "invalid" #then invalid
        else:
            return "valid" #else valid


print(check_url("https://codedex.io"))