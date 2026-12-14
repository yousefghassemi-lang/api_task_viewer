import tiktoken

# Select the tokenizer associated with this example model.
encoding = tiktoken.encoding_for_model("gpt-5")

text = "Artificial intelligence is interesting."

# Convert the text into token IDs.
token_ids = encoding.encode(text)

# Count the tokens.
token_count = len(token_ids)

print("Original text:", text)
print("Token IDs:", token_ids)
print("Token count:", token_count)

# Convert the token IDs back into text.
decoded_text = encoding.decode(token_ids)

print("Decoded text:", decoded_text)