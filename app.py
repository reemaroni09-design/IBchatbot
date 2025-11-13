{\rtf1\ansi\ansicpg1252\cocoartf2822
\cocoatextscaling0\cocoaplatform0{\fonttbl\f0\fmodern\fcharset0 Courier;}
{\colortbl;\red255\green255\blue255;\red188\green135\blue186;\red30\green31\blue33;\red202\green202\blue202;
\red113\green171\blue89;\red212\green212\blue212;\red194\green126\blue101;\red70\green137\blue204;\red88\green147\blue206;
\red212\green214\blue154;\red140\green211\blue254;\red113\green184\blue255;\red167\green197\blue152;\red67\green192\blue160;
}
{\*\expandedcolortbl;;\cssrgb\c78824\c61176\c77647;\cssrgb\c15686\c16471\c17255;\cssrgb\c83137\c83137\c83137;
\cssrgb\c50980\c71765\c42353;\cssrgb\c86275\c86275\c86275;\cssrgb\c80784\c56863\c47059;\cssrgb\c33725\c61176\c83922;\cssrgb\c41176\c64706\c84314;
\cssrgb\c86275\c86275\c66667;\cssrgb\c61176\c86275\c99608;\cssrgb\c50980\c77647\c100000;\cssrgb\c70980\c80784\c65882;\cssrgb\c30588\c78824\c69020;
}
\margl1440\margr1440\vieww11520\viewh8400\viewkind0
\deftab720
\pard\pardeftab720\partightenfactor0

\f0\fs28 \cf2 \cb3 \expnd0\expndtw0\kerning0
\outl0\strokewidth0 \strokec2 import\cf4 \strokec4  streamlit \cf2 \strokec2 as\cf4 \strokec4  st\cb1 \
\cf2 \cb3 \strokec2 import\cf4 \strokec4  openai\cb1 \
\cf2 \cb3 \strokec2 from\cf4 \strokec4  openai \cf2 \strokec2 import\cf4 \strokec4  OpenAI\cb1 \
\cf2 \cb3 \strokec2 import\cf4 \strokec4  time\cb1 \
\
\pard\pardeftab720\partightenfactor0
\cf5 \cb3 \strokec5 # Initialize OpenAI client\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf4 \cb3 client = OpenAI\cf6 \strokec6 (\cf4 \strokec4 api_key=st.secrets\cf6 \strokec6 [\cf7 \strokec7 "secrets"\cf6 \strokec6 ][\cf7 \strokec7 "OPENAI_API_KEY"\cf6 \strokec6 ])\cf4 \cb1 \strokec4 \
\
\cb3 model = \cf7 \strokec7 "gpt-3.5-turbo"\cf4 \cb1 \strokec4 \
\
\pard\pardeftab720\partightenfactor0
\cf5 \cb3 \strokec5 #  ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~\cf4 \cb1 \strokec4 \
\cf5 \cb3 \strokec5 #                        CUSTOMIZE YOUR APP COLOR AND FONT BELOW\cf4 \cb1 \strokec4 \
\cf5 \cb3 \strokec5 #  ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~\cf4 \cb1 \strokec4 \
\cf5 \cb3 \strokec5 # Customize your app font, font color, and background color using markdown\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf4 \cb3 st.markdown\cf6 \strokec6 (\cf7 \strokec7 """\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf7 \cb3 \strokec7 <style>\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7 /* Apply font and color to all elements inside the app */\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7 .stApp \{\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7    font-family: 'Helvetica' !important; /* FILL IN in any font you want */\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7    color: #00000 !important;  /* FILL IN any color you want */\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7    background-color: #0b5394 !important;   /* optional: Change app background color */\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7 \}\cf4 \cb1 \strokec4 \
\
\cf7 \cb3 \strokec7 /* Apply font and text color inheritance to child elements */\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7 .stApp * \{\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7    font-family: inherit !important;\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7    color: inherit !important;\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7 \}\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7 </style>\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7 """\cf6 \strokec6 ,\cf4 \strokec4  unsafe_allow_html=\cf8 \strokec8 True\cf6 \strokec6 )\cf4 \cb1 \strokec4 \
\
\pard\pardeftab720\partightenfactor0
\cf5 \cb3 \strokec5 # Function to create a new vector store and upload files\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf9 \cb3 \strokec9 def\cf4 \strokec4  \cf10 \strokec10 create_vector_store\cf4 \strokec4 (\cf11 \strokec11 files\cf4 \strokec4 )\cf6 \strokec6 :\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf4 \cb3     vector_store = client.vector_stores.create\cf6 \strokec6 (\cf4 \strokec4 name=\cf7 \strokec7 "Corpus"\cf6 \strokec6 )\cf4 \cb1 \strokec4 \
\cb3     file_streams = \cf6 \strokec6 [(\cf11 \strokec11 file\cf4 \strokec4 .name\cf6 \strokec6 ,\cf4 \strokec4  \cf11 \strokec11 file\cf6 \strokec6 )\cf4 \strokec4  \cf2 \strokec2 for\cf4 \strokec4  \cf11 \strokec11 file\cf4 \strokec4  \cf12 \strokec12 in\cf4 \strokec4  files\cf6 \strokec6 ]\cf4 \cb1 \strokec4 \
\cb3     client.vector_stores.file_batches.upload_and_poll\cf6 \strokec6 (\cf4 \cb1 \strokec4 \
\cb3         vector_store_id=vector_store.id\cf6 \strokec6 ,\cf4 \strokec4  files=file_streams\cb1 \
\cb3     \cf6 \strokec6 )\cf4 \cb1 \strokec4 \
\cb3     \cf2 \strokec2 return\cf4 \strokec4  vector_store\cb1 \
\
\pard\pardeftab720\partightenfactor0
\cf5 \cb3 \strokec5 # Function to add files to an existing vector store\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf9 \cb3 \strokec9 def\cf4 \strokec4  \cf10 \strokec10 add_files_to_vector_store\cf4 \strokec4 (\cf11 \strokec11 vector_store_id\cf4 \strokec4 , \cf11 \strokec11 files\cf4 \strokec4 )\cf6 \strokec6 :\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf4 \cb3     file_streams = \cf6 \strokec6 [(\cf11 \strokec11 file\cf4 \strokec4 .name\cf6 \strokec6 ,\cf4 \strokec4  \cf11 \strokec11 file\cf6 \strokec6 )\cf4 \strokec4  \cf2 \strokec2 for\cf4 \strokec4  \cf11 \strokec11 file\cf4 \strokec4  \cf12 \strokec12 in\cf4 \strokec4  files\cf6 \strokec6 ]\cf4 \cb1 \strokec4 \
\cb3     batch = client.vector_stores.file_batches.upload_and_poll\cf6 \strokec6 (\cf4 \cb1 \strokec4 \
\cb3         vector_store_id=vector_store_id\cf6 \strokec6 ,\cf4 \strokec4  files=file_streams\cb1 \
\cb3     \cf6 \strokec6 )\cf4 \cb1 \strokec4 \
\cb3     \cf2 \strokec2 return\cf4 \strokec4  batch\cb1 \
\
\pard\pardeftab720\partightenfactor0
\cf5 \cb3 \strokec5 # Function to get assistant response with citations\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf9 \cb3 \strokec9 def\cf4 \strokec4  \cf10 \strokec10 get_assistant_response\cf4 \strokec4 (\cf11 \strokec11 assistant\cf4 \strokec4 , \cf11 \strokec11 input_text\cf4 \strokec4 , \cf11 \strokec11 thread_id\cf4 \strokec4 )\cf6 \strokec6 :\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf4 \cb3     message = client.beta.threads.messages.create\cf6 \strokec6 (\cf4 \cb1 \strokec4 \
\cb3         thread_id=thread_id\cf6 \strokec6 ,\cf4 \cb1 \strokec4 \
\cb3         role=\cf7 \strokec7 "user"\cf6 \strokec6 ,\cf4 \cb1 \strokec4 \
\cb3         content=input_text\cb1 \
\cb3     \cf6 \strokec6 )\cf4 \cb1 \strokec4 \
\
\cb3     run = client.beta.threads.runs.create\cf6 \strokec6 (\cf4 \cb1 \strokec4 \
\cb3         thread_id=thread_id\cf6 \strokec6 ,\cf4 \cb1 \strokec4 \
\cb3         assistant_id=assistant.id\cf6 \strokec6 ,\cf4 \cb1 \strokec4 \
\cb3     \cf6 \strokec6 )\cf4 \cb1 \strokec4 \
\
\cb3     \cf5 \strokec5 # Wait for the run to complete\cf4 \cb1 \strokec4 \
\cb3     \cf2 \strokec2 while\cf4 \strokec4  \cf8 \strokec8 True\cf6 \strokec6 :\cf4 \cb1 \strokec4 \
\cb3         run_status = client.beta.threads.runs.retrieve\cf6 \strokec6 (\cf4 \cb1 \strokec4 \
\cb3             thread_id=thread_id\cf6 \strokec6 ,\cf4 \cb1 \strokec4 \
\cb3             run_id=run.id\cb1 \
\cb3         \cf6 \strokec6 )\cf4 \cb1 \strokec4 \
\cb3         \cf2 \strokec2 if\cf4 \strokec4  run_status.status == \cf7 \strokec7 'completed'\cf6 \strokec6 :\cf4 \cb1 \strokec4 \
\cb3             \cf2 \strokec2 break\cf4 \cb1 \strokec4 \
\cb3         \cf2 \strokec2 elif\cf4 \strokec4  run_status.status \cf12 \strokec12 in\cf4 \strokec4  \cf6 \strokec6 [\cf7 \strokec7 'failed'\cf6 \strokec6 ,\cf4 \strokec4  \cf7 \strokec7 'cancelled'\cf6 \strokec6 ,\cf4 \strokec4  \cf7 \strokec7 'expired'\cf6 \strokec6 ]:\cf4 \cb1 \strokec4 \
\cb3             \cf10 \strokec10 print\cf6 \strokec6 (\cf9 \strokec9 f\cf7 \strokec7 "Run failed with status: \cf6 \strokec6 \{\cf4 \strokec4 run_status.status\cf6 \strokec6 \}\cf7 \strokec7 "\cf6 \strokec6 )\cf4 \cb1 \strokec4 \
\cb3             \cf2 \strokec2 return\cf4 \strokec4  \cf8 \strokec8 None\cf6 \strokec6 ,\cf4 \strokec4  \cf6 \strokec6 []\cf4 \cb1 \strokec4 \
\cb3         time.sleep\cf6 \strokec6 (\cf13 \strokec13 1\cf6 \strokec6 )\cf4 \cb1 \strokec4 \
\
\cb3     \cf5 \strokec5 # Get most recent message\cf4 \cb1 \strokec4 \
\cb3     messages = client.beta.threads.messages.\cf14 \strokec14 list\cf6 \strokec6 (\cf4 \cb1 \strokec4 \
\cb3         thread_id=thread_id\cf6 \strokec6 ,\cf4 \cb1 \strokec4 \
\cb3         order=\cf7 \strokec7 "desc"\cf6 \strokec6 ,\cf4 \cb1 \strokec4 \
\cb3         limit=\cf13 \strokec13 1\cf4 \cb1 \strokec4 \
\cb3     \cf6 \strokec6 )\cf4 \cb1 \strokec4 \
\
\cb3     latest_message = messages.data\cf6 \strokec6 [\cf13 \strokec13 0\cf6 \strokec6 ]\cf4 \cb1 \strokec4 \
\cb3     \cf2 \strokec2 if\cf4 \strokec4  latest_message.role != \cf7 \strokec7 "assistant"\cf4 \strokec4  \cf12 \strokec12 or\cf4 \strokec4  latest_message.run_id != run.id\cf6 \strokec6 :\cf4 \cb1 \strokec4 \
\cb3         \cf2 \strokec2 return\cf4 \strokec4  \cf8 \strokec8 None\cf6 \strokec6 ,\cf4 \strokec4  \cf6 \strokec6 []\cf4 \cb1 \strokec4 \
\
\cb3     message_content = latest_message.content\cf6 \strokec6 [\cf13 \strokec13 0\cf6 \strokec6 ]\cf4 \strokec4 .text\cb1 \
\cb3     annotations = message_content.annotations\cb1 \
\
\cb3     \cf5 \strokec5 # Reset citations for this single response\cf4 \cb1 \strokec4 \
\cb3     citations = \cf6 \strokec6 \{\}\cf4 \cb1 \strokec4 \
\cb3     citation_counter = \cf13 \strokec13 0\cf4 \cb1 \strokec4 \
\
\cb3     \cf5 \strokec5 # Process annotations\cf4 \cb1 \strokec4 \
\cb3     \cf2 \strokec2 for\cf4 \strokec4  annotation \cf12 \strokec12 in\cf4 \strokec4  annotations\cf6 \strokec6 :\cf4 \cb1 \strokec4 \
\cb3         \cf2 \strokec2 if\cf4 \strokec4  file_citation := \cf10 \strokec10 getattr\cf6 \strokec6 (\cf4 \strokec4 annotation\cf6 \strokec6 ,\cf4 \strokec4  \cf7 \strokec7 "file_citation"\cf6 \strokec6 ,\cf4 \strokec4  \cf8 \strokec8 None\cf6 \strokec6 ):\cf4 \cb1 \strokec4 \
\cb3             \cf2 \strokec2 if\cf4 \strokec4  file_citation.file_id \cf12 \strokec12 not\cf4 \strokec4  \cf12 \strokec12 in\cf4 \strokec4  citations\cf6 \strokec6 :\cf4 \cb1 \strokec4 \
\cb3                 cited_file = client.files.retrieve\cf6 \strokec6 (\cf4 \strokec4 file_citation.file_id\cf6 \strokec6 )\cf4 \cb1 \strokec4 \
\cb3                 citations\cf6 \strokec6 [\cf4 \strokec4 file_citation.file_id\cf6 \strokec6 ]\cf4 \strokec4  = \cf6 \strokec6 (\cf4 \strokec4 citation_counter\cf6 \strokec6 ,\cf4 \strokec4  cited_file.filename\cf6 \strokec6 )\cf4 \cb1 \strokec4 \
\cb3                 \cf5 \strokec5 # Replace the annotation text with clean citation format\cf4 \cb1 \strokec4 \
\cb3                 message_content.value = message_content.value.replace\cf6 \strokec6 (\cf4 \strokec4 annotation.text\cf6 \strokec6 ,\cf4 \strokec4  \cf9 \strokec9 f\cf7 \strokec7 "[\cf6 \strokec6 \{\cf4 \strokec4 citation_counter\cf6 \strokec6 \}\cf7 \strokec7 ]"\cf6 \strokec6 )\cf4 \cb1 \strokec4 \
\cb3                 citation_counter += \cf13 \strokec13 1\cf4 \cb1 \strokec4 \
\cb3             \cf2 \strokec2 else\cf6 \strokec6 :\cf4 \cb1 \strokec4 \
\cb3                 \cf5 \strokec5 # Use existing citation number for duplicate file\cf4 \cb1 \strokec4 \
\cb3                 existing_index = citations\cf6 \strokec6 [\cf4 \strokec4 file_citation.file_id\cf6 \strokec6 ][\cf13 \strokec13 0\cf6 \strokec6 ]\cf4 \cb1 \strokec4 \
\cb3                 message_content.value = message_content.value.replace\cf6 \strokec6 (\cf4 \strokec4 annotation.text\cf6 \strokec6 ,\cf4 \strokec4  \cf9 \strokec9 f\cf7 \strokec7 "[\cf6 \strokec6 \{\cf4 \strokec4 existing_index\cf6 \strokec6 \}\cf7 \strokec7 ]"\cf6 \strokec6 )\cf4 \cb1 \strokec4 \
\
\cb3     \cf5 \strokec5 # Format citations for return - sorted by index\cf4 \cb1 \strokec4 \
\cb3     formatted_citations = \cf6 \strokec6 []\cf4 \cb1 \strokec4 \
\cb3     \cf2 \strokec2 if\cf4 \strokec4  citations\cf6 \strokec6 :\cf4 \cb1 \strokec4 \
\cb3         \cf2 \strokec2 for\cf4 \strokec4  _\cf6 \strokec6 ,\cf4 \strokec4  \cf6 \strokec6 (\cf4 \strokec4 index\cf6 \strokec6 ,\cf4 \strokec4  filename\cf6 \strokec6 )\cf4 \strokec4  \cf12 \strokec12 in\cf4 \strokec4  \cf10 \strokec10 sorted\cf6 \strokec6 (\cf4 \strokec4 citations.items\cf6 \strokec6 (),\cf4 \strokec4  key=\cf9 \strokec9 lambda\cf4 \strokec4  x\cf6 \strokec6 :\cf4 \strokec4  x\cf6 \strokec6 [\cf13 \strokec13 1\cf6 \strokec6 ][\cf13 \strokec13 0\cf6 \strokec6 ]):\cf4 \cb1 \strokec4 \
\cb3             formatted_citations.append\cf6 \strokec6 (\cf9 \strokec9 f\cf7 \strokec7 "[\cf6 \strokec6 \{\cf4 \strokec4 index\cf6 \strokec6 \}\cf7 \strokec7 ] \cf6 \strokec6 \{\cf4 \strokec4 filename\cf6 \strokec6 \}\cf7 \strokec7 "\cf6 \strokec6 )\cf4 \cb1 \strokec4 \
\
\cb3         \cf5 \strokec5 # Always append correct references to the response\cf4 \cb1 \strokec4 \
\cb3         message_content.value += \cf7 \strokec7 "\\n\\nReferences:\\n"\cf4 \cb1 \strokec4 \
\cb3         \cf2 \strokec2 for\cf4 \strokec4  citation \cf12 \strokec12 in\cf4 \strokec4  formatted_citations\cf6 \strokec6 :\cf4 \cb1 \strokec4 \
\cb3             message_content.value += \cf9 \strokec9 f\cf7 \strokec7 "\'95 \cf6 \strokec6 \{\cf4 \strokec4 citation\cf6 \strokec6 \}\cf7 \strokec7 \\n"\cf4 \cb1 \strokec4 \
\
\cb3     \cf2 \strokec2 return\cf4 \strokec4  message_content.value\cf6 \strokec6 ,\cf4 \strokec4  formatted_citations\cb1 \
\
\pard\pardeftab720\partightenfactor0
\cf5 \cb3 \strokec5 # Initialize session state\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf2 \cb3 \strokec2 for\cf4 \strokec4  key \cf12 \strokec12 in\cf4 \strokec4  \cf6 \strokec6 [\cf7 \strokec7 'assistant'\cf6 \strokec6 ,\cf4 \strokec4  \cf7 \strokec7 'thread_id'\cf6 \strokec6 ,\cf4 \strokec4  \cf7 \strokec7 'messages'\cf6 \strokec6 ,\cf4 \strokec4  \cf7 \strokec7 'files_uploaded'\cf6 \strokec6 ,\cf4 \strokec4  \cf7 \strokec7 'vector_store'\cf6 \strokec6 ,\cf4 \strokec4  \cf7 \strokec7 'uploaded_file_names'\cf6 \strokec6 ]:\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf4 \cb3     \cf2 \strokec2 if\cf4 \strokec4  key \cf12 \strokec12 not\cf4 \strokec4  \cf12 \strokec12 in\cf4 \strokec4  st.session_state\cf6 \strokec6 :\cf4 \cb1 \strokec4 \
\cb3         st.session_state\cf6 \strokec6 [\cf4 \strokec4 key\cf6 \strokec6 ]\cf4 \strokec4  = \cf6 \strokec6 []\cf4 \strokec4  \cf2 \strokec2 if\cf4 \strokec4  key == \cf7 \strokec7 'messages'\cf4 \strokec4  \cf2 \strokec2 else\cf4 \strokec4  \cf14 \strokec14 set\cf6 \strokec6 ()\cf4 \strokec4  \cf2 \strokec2 if\cf4 \strokec4  key == \cf7 \strokec7 'uploaded_file_names'\cf4 \strokec4  \cf2 \strokec2 else\cf4 \strokec4  \cf8 \strokec8 None\cf4 \cb1 \strokec4 \
\
\pard\pardeftab720\partightenfactor0
\cf5 \cb3 \strokec5 #  ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~\cf4 \cb1 \strokec4 \
\cf5 \cb3 \strokec5 #                         CREATE YOUR APP TITLE AND SUBHEADER BELOW\cf4 \cb1 \strokec4 \
\cf5 \cb3 \strokec5 #  ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf4 \cb3 st.title\cf6 \strokec6 (\cf7 \strokec7 "IB ASSISTANT \uc0\u55356 \u57104 "\cf6 \strokec6 )\cf4 \strokec4  \cf5 \strokec5 # TO-DO - FILL IN YOUR APP TITLE\cf4 \cb1 \strokec4 \
\cb3 st.subheader\cf6 \strokec6 (\cf7 \strokec7 "a personal assistant dedicated to your academic needs"\cf6 \strokec6 )\cf4 \strokec4  \cf5 \strokec5 # TO-DO - FILL IN YOUR APP SUBHEADER - What message should the user see first?\cf4 \cb1 \strokec4 \
\
\pard\pardeftab720\partightenfactor0
\cf5 \cb3 \strokec5 # Streamlit file uploader\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf4 \cb3 uploaded_files = st.file_uploader\cf6 \strokec6 (\cf7 \strokec7 "Upload files"\cf6 \strokec6 ,\cf4 \strokec4  \cf14 \strokec14 type\cf4 \strokec4 =\cf6 \strokec6 [\cf7 \strokec7 "pdf"\cf6 \strokec6 ,\cf4 \strokec4  \cf7 \strokec7 "docx"\cf6 \strokec6 ,\cf4 \strokec4  \cf7 \strokec7 "pptx"\cf6 \strokec6 ,\cf4 \strokec4  \cf7 \strokec7 "txt"\cf6 \strokec6 ],\cf4 \strokec4  accept_multiple_files=\cf8 \strokec8 True\cf6 \strokec6 )\cf4 \cb1 \strokec4 \
\
\pard\pardeftab720\partightenfactor0
\cf2 \cb3 \strokec2 if\cf4 \strokec4  uploaded_files\cf6 \strokec6 :\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf4 \cb3     new_files = \cf6 \strokec6 [\cf11 \strokec11 file\cf4 \strokec4  \cf2 \strokec2 for\cf4 \strokec4  \cf11 \strokec11 file\cf4 \strokec4  \cf12 \strokec12 in\cf4 \strokec4  uploaded_files \cf2 \strokec2 if\cf4 \strokec4  \cf11 \strokec11 file\cf4 \strokec4 .name \cf12 \strokec12 not\cf4 \strokec4  \cf12 \strokec12 in\cf4 \strokec4  st.session_state.uploaded_file_names\cf6 \strokec6 ]\cf4 \cb1 \strokec4 \
\
\cb3     \cf2 \strokec2 if\cf4 \strokec4  new_files\cf6 \strokec6 :\cf4 \cb1 \strokec4 \
\cb3         \cf2 \strokec2 if\cf4 \strokec4  st.session_state.vector_store \cf12 \strokec12 is\cf4 \strokec4  \cf8 \strokec8 None\cf6 \strokec6 :\cf4 \cb1 \strokec4 \
\cb3             st.session_state.vector_store = create_vector_store\cf6 \strokec6 (\cf4 \strokec4 new_files\cf6 \strokec6 )\cf4 \cb1 \strokec4 \
\cb3         \cf2 \strokec2 else\cf6 \strokec6 :\cf4 \cb1 \strokec4 \
\cb3             add_files_to_vector_store\cf6 \strokec6 (\cf4 \strokec4 st.session_state.vector_store.id\cf6 \strokec6 ,\cf4 \strokec4  new_files\cf6 \strokec6 )\cf4 \cb1 \strokec4 \
\
\cb3         st.session_state.uploaded_file_names.update\cf6 \strokec6 (\cf11 \strokec11 file\cf4 \strokec4 .name \cf2 \strokec2 for\cf4 \strokec4  \cf11 \strokec11 file\cf4 \strokec4  \cf12 \strokec12 in\cf4 \strokec4  new_files\cf6 \strokec6 )\cf4 \cb1 \strokec4 \
\cb3         st.success\cf6 \strokec6 (\cf9 \strokec9 f\cf7 \strokec7 "Uploaded \cf6 \strokec6 \{\cf10 \strokec10 len\cf6 \strokec6 (\cf4 \strokec4 new_files\cf6 \strokec6 )\}\cf7 \strokec7  new file(s)."\cf6 \strokec6 )\cf4 \cb1 \strokec4 \
\
\pard\pardeftab720\partightenfactor0
\cf5 \cb3 \strokec5 #  ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~\cf4 \cb1 \strokec4 \
\cf5 \cb3 \strokec5 #                         CREATE YOUR SPECIFIC ASSISTANT BELOW\cf4 \cb1 \strokec4 \
\cf5 \cb3 \strokec5 #  ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~\cf4 \cb1 \strokec4 \
\
\pard\pardeftab720\partightenfactor0
\cf4 \cb3     \cf5 \strokec5 # Create assistant if it doesn't exist\cf4 \cb1 \strokec4 \
\cb3     \cf2 \strokec2 if\cf4 \strokec4  st.session_state.assistant \cf12 \strokec12 is\cf4 \strokec4  \cf8 \strokec8 None\cf6 \strokec6 :\cf4 \cb1 \strokec4 \
\cb3         st.session_state.assistant = client.beta.assistants.create\cf6 \strokec6 (\cf4 \strokec4  \cf5 \strokec5 # TO-DO - FILL IN YOUR ASSISTANT NAME, INSTRUCTIONS, AND TOOLS\cf4 \cb1 \strokec4 \
\cb3             name=\cf7 \strokec7 "bob"\cf6 \strokec6 ,\cf4 \strokec4  \cf5 \strokec5 # TO-DO - What should your assistant be called?\cf4 \cb1 \strokec4 \
\cb3             instructions=\cf7 \strokec7 """\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf7 \cb3 \strokec7           You are a friendly assitant designed to explain complex ideas with visuals for simple understanding. dont give the user the awnser right away guide them towards the awnser, explain with bullet points"""\cf6 \strokec6 ,\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf4 \cb3             model=model\cf6 \strokec6 ,\cf4 \cb1 \strokec4 \
\cb3             tools=\cf6 \strokec6 [\{\cf7 \strokec7 "type"\cf6 \strokec6 :\cf4 \strokec4  \cf7 \strokec7 "file_search"\cf6 \strokec6 \}],\cf4 \strokec4  \cf5 \strokec5 # TO-DO - What tool does the assistant need to efficiently search files using the vector store?\cf4 \cb1 \strokec4 \
\cb3         \cf6 \strokec6 )\cf4 \cb1 \strokec4 \
\
\cb3     \cf5 \strokec5 # Update assistant's vector store connection\cf4 \cb1 \strokec4 \
\cb3     client.beta.assistants.update\cf6 \strokec6 (\cf4 \cb1 \strokec4 \
\cb3         assistant_id=st.session_state.assistant.id\cf6 \strokec6 ,\cf4 \cb1 \strokec4 \
\cb3         tool_resources=\cf6 \strokec6 \{\cf7 \strokec7 "file_search"\cf6 \strokec6 :\cf4 \strokec4  \cf6 \strokec6 \{\cf7 \strokec7 "vector_store_ids"\cf6 \strokec6 :\cf4 \strokec4  \cf6 \strokec6 [\cf4 \strokec4 st.session_state.vector_store.id\cf6 \strokec6 ]\}\}\cf4 \cb1 \strokec4 \
\cb3     \cf6 \strokec6 )\cf4 \cb1 \strokec4 \
\
\cb3     \cf5 \strokec5 # Create thread if it doesn't exist\cf4 \cb1 \strokec4 \
\cb3     \cf2 \strokec2 if\cf4 \strokec4  st.session_state.thread_id \cf12 \strokec12 is\cf4 \strokec4  \cf8 \strokec8 None\cf6 \strokec6 :\cf4 \cb1 \strokec4 \
\cb3         thread = client.beta.threads.create\cf6 \strokec6 ()\cf4 \cb1 \strokec4 \
\cb3         st.session_state.thread_id = thread.id\cb1 \
\
\cb3     \cf5 \strokec5 # Show uploaded files\cf4 \cb1 \strokec4 \
\cb3     st.write\cf6 \strokec6 (\cf7 \strokec7 "Uploaded files:"\cf6 \strokec6 )\cf4 \cb1 \strokec4 \
\cb3     \cf2 \strokec2 for\cf4 \strokec4  \cf11 \strokec11 file\cf4 \strokec4  \cf12 \strokec12 in\cf4 \strokec4  uploaded_files\cf6 \strokec6 :\cf4 \cb1 \strokec4 \
\cb3         st.write\cf6 \strokec6 (\cf9 \strokec9 f\cf7 \strokec7 "\'95 \cf6 \strokec6 \{\cf11 \strokec11 file\cf4 \strokec4 .name\cf6 \strokec6 \}\cf7 \strokec7 "\cf6 \strokec6 )\cf4 \cb1 \strokec4 \
\
\cb3     st.session_state.files_uploaded = \cf8 \strokec8 True\cf4 \cb1 \strokec4 \
\
\pard\pardeftab720\partightenfactor0
\cf5 \cb3 \strokec5 # Display conversation history\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf2 \cb3 \strokec2 for\cf4 \strokec4  msg \cf12 \strokec12 in\cf4 \strokec4  st.session_state.messages\cf6 \strokec6 :\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf4 \cb3     \cf2 \strokec2 with\cf4 \strokec4  st.chat_message\cf6 \strokec6 (\cf4 \strokec4 msg\cf6 \strokec6 [\cf7 \strokec7 "role"\cf6 \strokec6 ]):\cf4 \cb1 \strokec4 \
\cb3         st.markdown\cf6 \strokec6 (\cf4 \strokec4 msg\cf6 \strokec6 [\cf7 \strokec7 "content"\cf6 \strokec6 ])\cf4 \cb1 \strokec4 \
\cb3         \cf5 \strokec5 # Don't display citations separately - they're now included in the assistant's response\cf4 \cb1 \strokec4 \
\
\pard\pardeftab720\partightenfactor0
\cf5 \cb3 \strokec5 # Chat input\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf2 \cb3 \strokec2 if\cf4 \strokec4  st.session_state.files_uploaded\cf6 \strokec6 :\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf4 \cb3     \cf2 \strokec2 if\cf4 \strokec4  user_input := st.chat_input\cf6 \strokec6 (\cf7 \strokec7 "Ask a question about your files..."\cf6 \strokec6 ):\cf4 \strokec4  \cf5 \strokec5 # TO-DO - Customize this placeholder text for your specific use case!\cf4 \cb1 \strokec4 \
\cb3         st.session_state.messages.append\cf6 \strokec6 (\{\cf7 \strokec7 "role"\cf6 \strokec6 :\cf4 \strokec4  \cf7 \strokec7 "user"\cf6 \strokec6 ,\cf4 \strokec4  \cf7 \strokec7 "content"\cf6 \strokec6 :\cf4 \strokec4  user_input\cf6 \strokec6 \})\cf4 \cb1 \strokec4 \
\cb3         \cf2 \strokec2 with\cf4 \strokec4  st.chat_message\cf6 \strokec6 (\cf7 \strokec7 "user"\cf6 \strokec6 ):\cf4 \cb1 \strokec4 \
\cb3             st.markdown\cf6 \strokec6 (\cf4 \strokec4 user_input\cf6 \strokec6 )\cf4 \cb1 \strokec4 \
\
\cb3         \cf2 \strokec2 with\cf4 \strokec4  st.chat_message\cf6 \strokec6 (\cf7 \strokec7 "assistant"\cf6 \strokec6 ):\cf4 \cb1 \strokec4 \
\cb3             \cf2 \strokec2 with\cf4 \strokec4  st.spinner\cf6 \strokec6 (\cf7 \strokec7 "Thinking..."\cf6 \strokec6 ):\cf4 \cb1 \strokec4 \
\cb3                 reply\cf6 \strokec6 ,\cf4 \strokec4  citations = get_assistant_response\cf6 \strokec6 (\cf4 \cb1 \strokec4 \
\cb3                     st.session_state.assistant\cf6 \strokec6 ,\cf4 \cb1 \strokec4 \
\cb3                     user_input\cf6 \strokec6 ,\cf4 \cb1 \strokec4 \
\cb3                     st.session_state.thread_id\cb1 \
\cb3                 \cf6 \strokec6 )\cf4 \cb1 \strokec4 \
\
\cb3             st.markdown\cf6 \strokec6 (\cf4 \strokec4 reply\cf6 \strokec6 )\cf4 \cb1 \strokec4 \
\cb3             st.session_state.messages.append\cf6 \strokec6 (\{\cf4 \cb1 \strokec4 \
\cb3                 \cf7 \strokec7 "role"\cf6 \strokec6 :\cf4 \strokec4  \cf7 \strokec7 "assistant"\cf6 \strokec6 ,\cf4 \cb1 \strokec4 \
\cb3                 \cf7 \strokec7 "content"\cf6 \strokec6 :\cf4 \strokec4  reply\cf6 \strokec6 ,\cf4 \cb1 \strokec4 \
\cb3                 \cf7 \strokec7 "citations"\cf6 \strokec6 :\cf4 \strokec4  citations\cb1 \
\cb3             \cf6 \strokec6 \})\cf4 \cb1 \strokec4 \
\
\pard\pardeftab720\partightenfactor0
\cf5 \cb3 \strokec5 # Clear conversation\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf2 \cb3 \strokec2 if\cf4 \strokec4  st.session_state.messages\cf6 \strokec6 :\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf4 \cb3     \cf2 \strokec2 if\cf4 \strokec4  st.button\cf6 \strokec6 (\cf7 \strokec7 "Clear Conversation"\cf6 \strokec6 ):\cf4 \cb1 \strokec4 \
\cb3         st.session_state.messages = \cf6 \strokec6 []\cf4 \cb1 \strokec4 \
\cb3         st.session_state.thread_id = client.beta.threads.create\cf6 \strokec6 ()\cf4 \strokec4 .id\cb1 \
\cb3         st.rerun\cf6 \strokec6 ()\cf4 \cb1 \strokec4 \
}