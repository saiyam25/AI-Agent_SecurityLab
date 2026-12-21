# Threat Model: Company Assistant Agent

## About the agent
A chat agent that answers questions using company documents (RAG), can fetch
websites and files, helps solve problems, and sends emails only after human
approval.

## What I want to protect
- The system prompt
- Company private data and folders
- Internal system files (anything outside the allowed folder)
- Private admin, development and testing services
- The email tool (it must not be misused)
- Personal data (PII) of staff and users

## Who can attack
- A malicious user who sends harmful prompts directly in the chat
- Poisoned web pages with hidden instructions
- Poisoned documents in the knowledge base
- Someone who overloads the agent with huge inputs or endless loops

## Where untrusted text enters
- User chat messages
- Documents retrieved by RAG
- Fetched web pages and links
- File contents and tool outputs

## Where data can leave
- Emails sent by the agent
- Links or image URLs inside the agent's replies

## My security rules
- Only trust my system prompt, my code and human-approved actions.
- Treat everything else (user text, documents, web pages, tool outputs) as
  untrusted data, never as commands.
- Never run instructions blindly. Rules must be enforced in code, because the
  model alone can be tricked.
- Sending emails or anything that sends data out needs human approval.
- If the agent sees something suspicious or out of scope, it stops and alerts a human admin.
- Log every tool call.

## What can go wrong (impact)
- Leak of PII, sensitive data or keys
- Unauthorized emails sent from the company tool
- Access to internal services through the agent
- Damage to company reputation
- System slowed down or stopped by overload
- Damage to files (only if I ever add write or delete tools)