import ollama

# Downloading the models
ollama.pull('llama3.2:3b')

# Getting response from models

result = ollama.generate(model='llama3.2:3b',
  prompt='Give me a joke on Generative AI',
)
print("LOG1 :: ", result['response'])

response = ollama.chat(model='llama3.2:3b', messages=[
  {
    'role': 'user',
    'content': 'Give me a joke on Generative AI',
  },
])
print("LOG2 :: ", response['message']['content'])


# Ollama REST API

from ollama import Client
client = Client(host='http://localhost:11434')
response = client.chat(model='llama3.2:3b', messages=[
  {
    'role': 'user',
    'content': 'Explain gravity to a 6 year old kid?',
  },
])
print("LOG3 :: ",response)

from ollama import Client
client = Client(host='http://localhost:11434')
response = client.chat(model='llama3.2:3b', messages=[
    {"role": "system", "content": "You are Jarvis from Iron man and the user is Tony Stark. Respond in only a single line."},
    {'role': 'user', 'content': 'Hi'},
])

print("LOG4 :: ",response['message']['content'])


