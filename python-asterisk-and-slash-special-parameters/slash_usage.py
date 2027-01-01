def slash_usage(positional_only, /, either):
    print(positional_only, either)


slash_usage("Frank", either="Dean")
slash_usage("Frank", "Dean")

# This would be invalid:
# slash_usage(positional_only="Frank", either="Dean")
# slash_usage(positional_only="Frank", "Dean")
