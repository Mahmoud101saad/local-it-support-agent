from knowledge import create_chunks

chunks = create_chunks()

print("Total chunks:", len(chunks))

for index, chunk in enumerate(chunks):
    print(f"\nChunk {index + 1}")
    print("-" * 40)
    print(chunk[:200])