check(len(contrib) == 7, "Compute one contribution per term.")
check(int(np.argmax(contrib)) == 0, "Use the customer's data: `X=customer`.")
__success__ = "Excellent! You can explain exactly why the model rates this customer highly."
