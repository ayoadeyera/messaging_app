import streamlit as st

# --- Core Logic (almost identical to before) ---
def generate_messages(message_template, names_string):
    """
    Takes the template and a string of names,
    then generates the personalized messages.
    """
    # 1. Split the string of names into a list. Each name should be on a new line.
    names_list = names_string.strip().split('\n')
    
    generated_messages = "" # Start with an empty string to hold the results

    # 2. Loop through each name and generate the personalized message.
    for name in names_list:
        clean_name = name.strip()
        if clean_name: # Ensure the line wasn't empty
            # Use the .replace() method to insert the name.
            personalized_message = message_template.replace('{name}', clean_name)
            
            # Add the generated message to our results string.
            generated_messages += f"--- For {clean_name} ---\n"
            generated_messages += f"{personalized_message}\n\n"
            
    return generated_messages

# --- Streamlit Web Interface ---

# st.title() creates a title on the webpage
st.title("Personalized Message Generator")

# st.text_area() creates a multi-line text box
message_template = st.text_area("1. Enter your message template. Use {name} as a placeholder.", height=150, value="Hi {name}, just wanted to check in and see how you're doing!")

names_input = st.text_area("2. Paste your list of names below (one name per line).", height=200, value="Alice\nBob\nCharlie")

# st.button() creates a button. If it's clicked, the code inside the 'if' block runs.
if st.button("Generate Messages"):
    if not message_template or not names_input:
        st.warning("Please fill in both the message template and the list of names.")
    else:
        # Call our function with the inputs from the text boxes
        final_messages = generate_messages(message_template, names_input)
        
        # st.code() displays text in a nice, monospaced block, perfect for copying.
        st.subheader("3. Your messages are ready! Copy the text below.")
        st.code(final_messages, language=None)