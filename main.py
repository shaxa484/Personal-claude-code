import argparse
import subprocess
import os
import sys
import json
from openai import OpenAI

API_KEY = os.getenv("OPENROUTER_API_KEY")
BASE_URL = os.getenv("OPENROUTER_BASE_URL", default="https://openrouter.ai/api/v1")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("-p", required=True)
    args = p.parse_args()

    if not API_KEY:
        raise RuntimeError("OPENROUTER_API_KEY is not set")

    client = OpenAI(api_key=API_KEY, base_url=BASE_URL)
    messages = [{"role": "user", "content": args.p}]
    while True:
        chat = client.chat.completions.create(
            model="anthropic/claude-haiku-4.5",
            messages=messages,
            tools=[
                {
                    "type":"function",
                    "function": {
                        "name":"Read",
                        "description": "Read and return the contents of a file",
                        "parameters": {
                            "type": "object",
                            "properties": {
                            "file_path": {
                            "type": "string",
                            "description": "The path to the file to read"
                            }
                            },
                            "required": ["file_path"]
                        }
                }
                },
                {
                    "type":"function",
                    "function":{
                        "name":"Write",
                        "description":"Write content to a file",
                        "parameters":{
                            "type":"object",
                            "required":["file_path","content"],
                            "properties":{
                                "file_path":{
                                    "type":"string",
                                    "description":"The path of the file to write to"
                                },
                                "content":{
                                    "type":"string",
                                    "description":"The content to write to the file"
                                }
                                   
                            }
                        }
                    }
                },
                {
                    "type":"function",
                    "function":{
                        "name":"Bash",
                        "description":"Execute a shell command",
                        "parameters":{
                            "type":"object",
                            "required":["command"],
                            "properties":{
                                "command":{
                                    "type":"string",
                                    "description":"The command to execute"
                                }
                            }
                        }
                    }
                }
            ]
        )
    
        if not chat.choices or len(chat.choices) == 0:
            raise RuntimeError("no choices in response")
        message = chat.choices[0].message
        assistant_message = {"role": "assistant"}
        if message.content:
                assistant_message["content"] = message.content
        if message.tool_calls:
                assistant_message["tool_calls"] = message.tool_calls
        messages.append(assistant_message)
        if not message.tool_calls:
            if message.content:
                   print(message.content)
            break
        for tool_call in message.tool_calls:
            print(f"Executing tool call: {tool_call.function.name}", file=sys.stderr)
            if tool_call.function.name =="Read":
                arguments = json.loads(tool_call.function.arguments)
                file_path = arguments.get("file_path")
                try:
                    with open(file_path, "r") as f:
                        result = f.read()
                except Exception as e:
                    result = f"Error reading file: {e}"
                messages.append({"role":"tool","tool_call_id":tool_call.id,"content":result})
            if tool_call.function.name =="Write":
                arguments=json.loads(tool_call.function.arguments)
                file_path=arguments.get("file_path")
                content=arguments.get("content")
                try:
                    with open(file_path,"w") as f:
                        f.write(content)
                    result=f"Successfully wrote to {file_path}"
                except Exception as e:
                    result=f"Error writing to file: {e}"
                messages.append({"role":"tool","tool_call_id":tool_call.id,"content":result})
            if tool_call.function.name=="Bash":
                arguments=json.loads(tool_call.function.arguments)
                command=arguments.get("command")
                try:
                    process=subprocess.run(command, shell=True, check=False, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
                    stdout_text=process.stdout.decode("utf-8",errors="replace")
                    stderr_text=process.stderr.decode("utf-8",errors="replace")
                    result= stdout_text if stdout_text else stderr_text
                    if not result:
                        result="Command executed with no output."
                except Exception as e:
                    result=f"Error executing command: {e}"
                messages.append({"role":"tool","tool_call_id":tool_call.id,"content":result})

        
        

       
        


if __name__ == "__main__":
    main()
