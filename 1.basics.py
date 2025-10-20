# =============== Strings & variables ===========
num = 2 * 24 *10
some_txt =  " in minutes ..."
print("Hello world " + str(num) + some_txt)
# Only works for python3 & above
print(f"Hello world {num} {some_txt}")
print(num)

# =============== Functions ===========
def print_msg(msg):
    print(msg)

print_msg("Konichiwa " + str(5000))