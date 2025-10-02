import imaplib, email
from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate

server = imaplib.IMAP4_SSL('imap.gmail.com')
server.login('testammaar@gmail.com', 'dlmj cuds tfso zezo')
server.select('inbox')


result, data = server.search(None, 'ALL')
print(result)
print()
print(data)
email_ids = data[0].split()
print(email_ids)

model = OllamaLLM(model='llama3.2:3b')
template = """
You are the personal assistant of the CEO of a highly succesful tech company and have strong experience with scheduling, professional relationships and replying to emails.
Give a brief paragraph summary of this email: {email}
"""
prompt = ChatPromptTemplate.from_template(template)
chain = prompt | model

for i in range(len(email_ids)):
    result, msg_data = server.fetch(email_ids[i], '(RFC822)')
    raw = msg_data[0][1]
    mesg = email.message_from_bytes(raw)
    content_list = []
    if mesg.is_multipart():
        for part in mesg.walk():
            content_type = part.get_content_type()
            disposition = str(part.get("Content-Disposition", "")).lower()
            if content_type == "text/plain" and "attachment" not in disposition:
                content_list.append(part.get_payload(decode=True).decode(errors='ignore'))
    else:
        content_list.append(mesg.get_payload(decode=True).decode(errors='ignore'))
    result = chain.invoke({'email':' '.join(content_list)})
    print(result)
    print()


'''for e_id in email_ids[:4]:
    result, msg_data = server.fetch(e_id, '(RFC822)')
    raw_email = msg_data[0][1]
    msg = email.message_from_bytes(raw_email)
    print("From:", msg['From'])
    print("Subject:", msg['Subject'])'''
