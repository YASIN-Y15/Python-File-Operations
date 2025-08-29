# File Operations with Error Handling
# Created by: YASIN-Y15

def modify_content(content):
    """Modify file content - convert to uppercase and add line numbers"""
    lines = content.split('\n')
    modified_lines = []
    
    for i, line in enumerate(lines, 1):
        if line.strip():  # Skip empty lines
            modified_line = f"{i}. {line.upper()}"
            modified_lines.append(modified_line)
    
    return '\n'.join(modified_lines)

def main():
    print("📁 File Read & Write Program")
    print("=" * 30)
    
    try:
        # Ask user for filename
        filename = input("Enter the filename to read: ").strip()
        
        # Read the file
        with open(filename, 'r') as file:
            content = file.read()
        
        print(f"✅ Successfully read '{filename}'")
        
        # Modify the content
        modified_content = modify_content(content)
        
        # Create output filename
        output_filename = f"modified_{filename}"
        
        # Write to new file
        with open(output_filename, 'w') as output_file:
            output_file.write(modified_content)
        
        print(f"✅ Modified content written to '{output_filename}'")
        print(f"📊 Original lines: {len(content.splitlines())}")
        print(f"📊 Modified lines: {len(modified_content.splitlines())}")
        
    except FileNotFoundError:
        print(f"❌ Error: File '{filename}' not found. Please check the filename.")
    
    except PermissionError:
        print(f"❌ Error: Permission denied to read '{filename}'.")
    
    except UnicodeDecodeError:
        print(f"❌ Error: Cannot read '{filename}' - it may be a binary file.")
    
    except Exception as e:
        print(f"❌ Unexpected error: {e}")

# Run the program
if __name__ == "__main__":
    main()