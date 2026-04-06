from ollama import embed, chat

embeddings = embed(model="custom_qwen" , input = ["hello there!", "How are you today?"])

#print(len(embeddings['embeddings'][1]))

response = chat(model="custom_qwen", messages=[
    {
        'role':'user',
        'content':'why did the chicken cross the road?'
    },   
])

print(response.message.content)