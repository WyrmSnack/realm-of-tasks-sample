# Automate the Boring Stuff with Python

## Synopsis

Automate the Boring Stuff with Python, 2nd Edition by Al Sweigart is a practical programming guide for total beginners. The book teaches Python programming through real-world automation projects that solve everyday problems. Instead of abstract programming concepts, readers learn by building programs that automate tasks like renaming files, updating spreadsheets, sending emails, filling out forms, and scraping websites. The book is designed for people who want to learn programming to get things done, not just for the sake of learning programming.

## Table of Contents

**Acknowledgments**  xxv

**Introduction**  xxvii
- Whom Is This Book For?  xxviii
- Conventions  xxviii
- What Is Programming?  xxix
  - What Is Python?  xxx
  - Programmers Don't Need to Know Much Math  xxx
  - You Are Not Too Old to Learn Programming  xxxi
  - Programming Is a Creative Activity  xxxi
- About This Book  xxxi
- Downloading and Installing Python  xxxiii
- Downloading and Installing Mu  xxxiv
- Starting Mu  xxxiv
- Starting IDLE  xxxv
- The Interactive Shell  xxxv
- Installing Third-Party Modules  xxxvi
- How to Find Help  xxxvi
- Asking Smart Programming Questions  xxxviii
- Summary  xxxix

**PART I: PYTHON PROGRAMMING BASICS**

**1. Python Basics**  3
- Entering Expressions into the Interactive Shell  3
- The Integer, Floating-Point, and String Data Types  4
- String Concatenation and Replication  7
- Storing Values in Variables  7
  - Assignment Statements  9
  - Variable Names  9
- Your First Program  10
- Dissecting Your Program  11
  - Comments  13
  - The print() Function  13
  - The input() Function  13
  - Printing the User's Name  14
  - The len() Function  14
  - The str(), int(), and float() Functions  14
- Summary  15
- Practice Questions  18

**2. Flow Control**  21
- Boolean Values  22
- Comparison Operators  23
- Boolean Operators  25
  - Binary Boolean Operators  25
  - The not Operator  26
- Mixing Boolean and Comparison Operators  26
- Elements of Flow Control  27
  - Conditions  27
  - Blocks of Code  27
- Program Execution  28
- Flow Control Statements  28
  - if Statements  28
  - else Statements  29
  - elif Statements  30
  - while Loop Statements  35
  - break Statements  39
  - continue Statements  40
  - for Loops and the range() Function  44
- Importing Modules  47
  - from import Statements  48
- Ending a Program Early with the sys.exit() Function  49
- A Short Program: Guess the Number  49
- A Short Program: Rock, Paper, Scissors  51
- Summary  55
- Practice Questions  55

**3. Functions**  57
- def Statements with Parameters  59
- Define, Call, Pass, Argument, Parameter  59
- Return Values and return Statements  60
- The None Value  61
- Keyword Arguments and the print() Function  62
- The Call Stack  63
- Local and Global Scope  65
  - Local Variables Cannot Be Used in the Global Scope  66
  - Local Scopes Cannot Use Variables in Other Local Scopes  67
  - Global Variables Can Be Read from a Local Scope  67
  - Local and Global Variables with the Same Name  68
- The global Statement  68
- Exception Handling  71
- A Short Program: Zigzag  72
- Summary  75
- Practice Questions  75

**4. Lists**  77
- The List Data Type  77
- Getting Individual Values in a List with Indexes  78
- Negative Indexes  79
- Getting Sublists with Slices  80
- Getting a List's Length with len()  81
- Changing Values in a List with Indexes  81
- List Concatenation and List Replication  82
- Removing Values from Lists with del Statements  82
- Working with Lists  83
- Using for Loops with Lists  84
- The in and not in Operators  85
- The Multiple Assignment Trick  85
- Augmented Assignment Operators  86
- Methods  87
- Finding a Value in a List with the index() Method  88
- Adding Values to Lists with the append() and insert() Methods  88
- Removing Values from Lists with remove()  89
- Sorting the Values in a List with the sort() Method  90
- Example Program: Magic 8 Ball with a List  91
- Sequence Data Types  92
- Mutable and Immutable Data Types  93
- The Tuple Data Type  94
- Converting Types with the list() and tuple() Functions  95
- References  96
- The copy Module's copy() and deepcopy() Functions  99
- Summary  100
- Practice Questions  103
- Practice Projects  104
  - Comma Code  104
  - Coin Flip Streaks  104
  - Character Picture Grid  105

**5. Dictionaries and Structuring Data**  111
- The Dictionary Data Type  111
- Dictionaries vs. Lists  112
- The keys(), values(), and items() Methods  113
- Checking Whether a Key or Value Exists in a Dictionary  115
- The get() Method  116
- The setdefault() Method  116
- Pretty Printing  118
- Using Data Structures to Model Real-World Things  119
  - A Tic-Tac-Toe Board  120
  - Nested Dictionaries and Lists  125
- Summary  126
- Practice Questions  126
- Practice Projects  127
  - Chess Dictionary Validator  127
  - Fantasy Game Inventory  127
  - List to Dictionary Function for Fantasy Game Inventory  128

**6. Manipulating Strings**  129
- Working with Strings  130
  - String Literals  130
  - Indexing and Slicing Strings  132
  - The in and not in Operators with Strings  133
  - Putting Strings Inside Other Strings  134
- Useful String Methods  134
  - The upper(), lower(), isupper(), and islower() Methods  135
  - The isX() Methods  136
  - The startswith() and endswith() Methods  138
  - The join() and split() Methods  138
  - Splitting Strings with the partition() Method  140
  - Justifying Text with the rjust(), ljust(), and center() Methods  140
  - Removing Whitespace with the strip(), rstrip(), and lstrip() Methods  142
  - Numeric Values of Characters with the ord() and chr() Functions  143
- Copying and Pasting Strings with the pyperclip Module  143
- Project: Multi-Clipboard Automatic Messages  144
  - Step 1: Program Design and Data Structures  144
  - Step 2: Handle Command Line Arguments  145
  - Step 3: Copy the Right Phrase  146
- Project: Adding Bullets to Wiki Markup  147
  - Step 1: Copy and Paste from the Clipboard  147
  - Step 2: Separate the Lines of Text and Add the Star  148
  - Step 3: Join the Modified Lines  148
- A Short Program: Pig Latin  149
- Summary  153
- Practice Questions  153
- Practice Projects  154
  - Table Printer  154
  - Zombie Dice Bots  155

**PART II: AUTOMATING TASKS**

**7. Pattern Matching with Regular Expressions**  161
- Finding Patterns of Text Without Regular Expressions  161
- Finding Patterns of Text with Regular Expressions  162
  - Creating Regex Objects  164
  - Matching Regex Objects  165
  - Review of Regular Expression Matching  165
- More Pattern Matching with Regular Expressions  166
  - Grouping with Parentheses  166
  - Matching Multiple Groups with the Pipe  168
  - Optional Matching with the Question Mark  168
  - Matching Zero or More with the Star  169
  - Matching One or More with the Plus  170
  - Matching Specific Repetitions with Braces  170
- Greedy and Non-greedy Matching  171
- The findall() Method  171
- Character Classes  172
- Making Your Own Character Classes  173
- The Caret and Dollar Sign Characters  174
- The Wildcard Character  175
  - Matching Everything with Dot-Star  175
  - Matching Newlines with the Dot Character  176
- Review of Regex Symbols  177
- Case-Insensitive Matching  177
- Substituting Strings with the sub() Method  178
- Managing Complex Regexes  178
- Combining re.IGNORECASE, re.DOTALL, and re.VERBOSE  179
- Project: Phone Number and Email Address Extractor  179
  - Step 1: Create a Regex for Phone Numbers  180
  - Step 2: Create a Regex for Email Addresses  181
  - Step 3: Find All Matches in the Clipboard Text  182
  - Step 4: Join the Matches into a String for the Clipboard  183
  - Running the Program  183
  - Ideas for Similar Programs  183
- Summary  184
- Practice Questions  184
- Practice Projects  186
  - Date Detection  186
  - Strong Password Detection  186
  - Regex Version of the strip() Method  186

**8. Input Validation**  187
- The PyInputPlus Module  188
- The min, max, greaterThan, and lessThan Keyword Arguments  190
- The blank Keyword Argument  191
- The limit, timeout, and default Keyword Arguments  191
- The allowRegexes and blockRegexes Keyword Arguments  192
- Passing a Custom Validation Function to inputCustom()  193
- Project: How to Keep an Idiot Busy for Hours  194
- Project: Multiplication Quiz  196
- Summary  197
- Practice Questions  198
- Practice Projects  198
  - Sandwich Maker  198
  - Write Your Own Multiplication Quiz  199

**9. Reading and Writing Files**  201
- Files and File Paths  201
  - Backslash on Windows and Forward Slash on macOS and Linux  202
  - Using the / Operator to Join Paths  204
  - The Current Working Directory  205
  - The Home Directory  206
  - Absolute vs. Relative Paths  206
  - Creating New Folders Using the os.makedirs() Function  207
  - Handling Absolute and Relative Paths  208
  - Getting the Parts of a File Path  209
  - Finding File Sizes and Folder Contents  212
  - Modifying a List of Files Using Glob Patterns  213
  - Checking Path Validity  214
- The File Reading/Writing Process  215
  - Opening Files with the open() Function  217
  - Reading the Contents of Files  217
  - Writing to Files  218
- Saving Variables with the shelve Module  219
- Saving Variables with the pprint.pformat() Function  220
- Project: Generating Random Quiz Files  221
  - Step 1: Store the Quiz Data in a Dictionary  222
  - Step 2: Create the Quiz File and Shuffle the Question Order  223
  - Step 3: Create the Answer Options  224
  - Step 4: Write Content to the Quiz and Answer Key Files  225
- Project: Updatable Multi-Clipboard  226
  - Step 1: Comments and Shelf Setup  227
  - Step 2: Save Clipboard Content with a Keyword  227
  - Step 3: List Keywords and Load a Keyword's Content  228
- Summary  229
- Practice Questions  229
- Practice Projects  229
  - Extending the Multi-Clipboard  229
  - Mad Libs  230
  - Regex Search  230

**10. Organizing Files**  231
- The shutil Module  232
  - Copying Files and Folders  232
  - Moving and Renaming Files and Folders  233
  - Permanently Deleting Files and Folders  234
  - Safe Deletes with the send2trash Module  235
- Walking a Directory Tree  235
- Compressing Files with the zipfile Module  237
  - Reading ZIP Files  238
  - Extracting from ZIP Files  238
  - Creating and Adding to ZIP Files  239
- Project: Renaming Files with American-Style Dates to European-Style Dates  240
  - Step 1: Create a Regex for American-Style Dates  240
  - Step 2: Identify the Date Parts from the Filenames  241
  - Step 3: Form the New Filename and Rename the Files  242
  - Ideas for Similar Programs  243
- Project: Backing Up a Folder into a ZIP File  243
  - Step 1: Figure Out the ZIP File's Name  243
  - Step 2: Create the New ZIP File  245
  - Step 3: Walk the Directory Tree and Add to the ZIP File  245
  - Ideas for Similar Programs  246
- Summary  246
- Practice Questions  247
- Practice Projects  247
  - Selective Copy  247
  - Deleting Unneeded Files  247
  - Filling in the Gaps  248

**11. Debugging**  249
- Raising Exceptions  250
- Getting the Traceback as a String  251
- Assertions  253
  - Using an Assertion in a Traffic Light Simulation  254
- Logging  255
  - Using the logging Module  256
  - Don't Debug with the print() Function  257
  - Logging Levels  258
  - Disabling Logging  259
  - Logging to a File  259
- Mu's Debugger  260
  - Continue  261
  - Step In  261
  - Step Over  261
  - Step Out  261
  - Stop  261
- Debugging a Number Adding Program  261
- Breakpoints  263
- Summary  264
- Practice Questions  265
- Practice Project  266
  - Debugging Coin Toss  266

**12. Web Scraping**  267
- Project: maplt.py with the webbrowser Module  268
  - Step 1: Figure Out the URL  268
  - Step 2: Handle the Command Line Arguments  269
  - Step 3: Handle the Clipboard Content and Launch the Browser  270
  - Ideas for Similar Programs  270
- Downloading Files from the Web with the requests Module  271
  - Downloading a Web Page with the requests.get() Function  271
  - Checking for Errors  272
- Saving Downloaded Files to the Hard Drive  273
- HTML  274
  - Resources for Learning HTML  274
  - A Quick Refresher  274
  - Viewing the Source HTML of a Web Page  275
  - Opening Your Browser's Developer Tools  276
  - Using the Developer Tools to Find HTML Elements  278
- Parsing HTML with the bs4 Module  279
  - Creating a BeautifulSoup Object from HTML  279
  - Finding an Element with the select() Method  280
  - Getting Data from an Element's Attributes  280
- Project: Opening All Search Results  282
  - Step 1: Get the Command Line Arguments and Request the Search Page  283
  - Step 2: Find All the Results  283
  - Step 3: Open Web Browsers for Each Result  284
  - Ideas for Similar Programs  285
- Project: Downloading All XKCD Comics  285
  - Step 1: Design the Program  286
  - Step 2: Download the Web Page  287
  - Step 3: Find and Download the Comic Image  288
  - Step 4: Save the Image and Find the Previous Comic  288
  - Ideas for Similar Programs  289
- Controlling the Browser with the selenium Module  290
  - Starting a selenium-Controlled Browser  291
  - Finding Elements on the Page  291
  - Clicking the Page  293
  - Filling Out and Submitting Forms  295
  - Sending Special Keys  295
  - Clicking Browser Buttons  296
  - More Information on Selenium  297
- Summary  297
- Practice Questions  297
- Practice Projects  298
  - Command Line Emailer  298
  - Image Site Downloader  298
  - 2048  299
  - Link Verification  299

**13. Working with Excel Spreadsheets**  301
- Excel Documents  302
- Installing the openpyxl Module  302
- Reading Excel Documents  302
  - Opening Excel Documents with OpenPyXL  303
  - Getting Sheets from the Workbook  304
  - Getting Cells from the Sheets  304
  - Converting Between Column Letters and Numbers  306
  - Getting Rows and Columns from the Sheets  306
  - Workbooks, Sheets, Cells  308
- Project: Reading Data from a Spreadsheet  308
  - Step 1: Read the Spreadsheet Data  309
  - Step 2: Populate the Data Structure  310
  - Step 3: Write the Results to a File  311
  - Ideas for Similar Programs  312
- Writing Excel Documents  313
  - Creating and Saving Excel Documents  313
  - Creating and Removing Sheets  314
  - Writing Values to Cells  314
- Project: Updating a Spreadsheet  315
  - Step 1: Set Up a Data Structure with the Update Information  316
  - Step 2: Check All Rows and Update Incorrect Prices  317
  - Ideas for Similar Programs  317
- Setting the Font Style of Cells  318
- Font Objects  318
- Formulas  319
- Adjusting Rows and Columns  320
  - Setting Row Height and Column Width  321
  - Merging and Unmerging Cells  322
  - Freezing Panes  322
- Charts  324
- Summary  325
- Practice Questions  326
- Practice Projects  326
  - Multiplication Table Maker  326
  - Blank Row Inserter  327
  - Spreadsheet Cell Inverter  327
  - Text Files to Spreadsheet  328
  - Spreadsheet to Text Files  328

**14. Working with Google Sheets**  329
- Installing and Setting Up EZSheets  329
  - Obtaining Credentials and Token Files  330
  - Revoking the Credentials File  332
- Spreadsheet Objects  332
  - Creating, Uploading, and Listing Spreadsheets  332
  - Spreadsheet Attributes  333
  - Downloading and Uploading Spreadsheets  334
  - Deleting Spreadsheets  335
- Sheet Objects  336
  - Reading and Writing Data  336
  - Creating and Deleting Sheets  337
  - Copying Sheets  341
- Working with Google Sheets Quotas  343
- Summary  343
- Practice Questions  344
- Practice Projects  344
  - Downloading Google Forms Data  345
  - Converting Spreadsheets to Other Formats  345
  - Finding Mistakes in a Spreadsheet  345

**15. Working with PDF and Word Documents**  347
- PDF Documents  347
  - Extracting Text from PDFs  348
  - Decrypting PDFs  349
  - Creating PDFs  350
- Project: Combining Select Pages from Many PDFs  355
  - Step 1: Find All PDF Files  355
  - Step 2: Open Each PDF  355
  - Step 3: Add Each Page  356
  - Step 4: Save the Results  357
  - Ideas for Similar Programs  357
- Word Documents  358
  - Reading Word Documents  358
  - Getting the Full Text from a .docx File  359
  - Styling Paragraph and Run Objects  360
  - Creating Word Documents with Nondefault Styles  361
  - Run Attributes  362
  - Writing Word Documents  362
  - Adding Headings  364
  - Adding Line and Page Breaks  366
  - Adding Pictures  366
- Creating PDFs from Word Documents  367
- Summary  367
- Practice Questions  368

**16. Working with CSV Files and JSON Data**  371
- CSV Files  371
- JSON Data  371
- Summary  371

**17. Keeping Time, Scheduling Tasks, and Launching Programs**  389
- The datetime Module  389
- The time Module  389
- The threading Module  389
- Launching Programs and Other Files  389
- Summary  389

**18. Sending Email and Text Messages**  415
- Sending Email with SMTP  415
  - Connecting to an SMTP Server  415
  - Sending the Basic Email  416
  - Starting TLS Encryption  416
  - Logging in to the SMTP Server  416
  - Sending an Email  417
- IMAP  418
  - Retrieving and Deleting Emails with IMAP  418
  - Getting the Body from a Raw Message  431
  - Deleting Emails  432
  - Disconnecting from the IMAP Server  433
- Project: Sending Member Dues Reminder Emails  433
  - Open the Excel File  434
  - Find All Unpaid Members  435
  - Send Customized Email Reminders  436
- Sending Text Messages with SMS Email Gateways  437
- Sending Text Messages with Twilio  438
  - Signing Up for a Twilio Account  439
  - Sending Text Messages  439
- Project: "Just Text Me" Module  441
- Summary  442
- Practice Questions  443
- Practice Projects  443
  - Random Chore Assignment Emailer  443
  - Umbrella Reminder  444
  - Auto Unsubscriber  444
  - Controlling Your Computer Through Email  444

**19. Manipulating Images**  447
- Computer Image Fundamentals  448
  - Colors and RGBA Values  448
  - Coordinates and Box Tuples  449
- Manipulating Images with Pillow  450
  - Working with the Image Data Type  451
  - Cropping Images  453
  - Copying and Pasting Images onto Other Images  454
  - Resizing an Image  456
  - Rotating and Flipping Images  457
  - Changing Individual Pixels  459
- Project: Adding a Logo  460
  - Open the Logo Image  461
  - Loop Over All Files and Open Images  462
  - Resize the Images  463
  - Add the Logo and Save the Changes  463
  - Ideas for Similar Programs  465
- Drawing on Images  465
  - Drawing Shapes  466
  - Drawing Text  468
- Summary  469
- Practice Questions  470
- Practice Projects  470
  - Extending and Fixing the Chapter Project Programs  470
  - Identifying Photo Folders on the Hard Drive  471
  - Custom Seating Cards  472

**20. Controlling the Keyboard and Mouse with GUI Automation**  473
- Installing the pyautogui Module  474
- Setting Up Accessibility Apps on macOS  474
- Staying on Track  475
  - Pauses and Fail-Safes  475
  - Shutting Down Everything by Logging Out  475
- Controlling Mouse Movement  475
  - Moving the Mouse  477
  - Getting the Mouse Position  477
- Controlling Mouse Interaction  478
  - Clicking the Mouse  478
  - Dragging the Mouse  479
  - Scrolling the Mouse  480
- Planning Your Mouse Movements  481
- Working with the Screen  482
  - Getting a Screenshot  482
  - Analyzing the Screenshot  483
- Image Recognition  484
- Getting Window Information  485
  - Obtaining the Active Window  486
  - Other Ways of Obtaining Windows  487
  - Manipulating Windows  487
- Controlling the Keyboard  489
  - Sending a String from the Keyboard  489
  - Key Names  490
  - Pressing and Releasing the Keyboard  491
  - Hotkey Combinations  492
- Setting Up Your GUI Automation Scripts  492
- Review of the PyAutoGUI Functions  493
- Project: Automatic Form Filler  495
  - Step 1: Figure Out the Steps  496
  - Step 2: Set Up Coordinates  496
  - Step 3: Start Typing Data  498
  - Step 4: Handle Select Lists and Radio Buttons  499
  - Step 5: Submit the Form and Wait  500
- Displaying Message Boxes  501
- Summary  502
- Practice Questions  503
- Practice Projects  503
  - Looking Busy  503
  - Using the Clipboard to Read a Text Field  503
  - Instant Messenger Bot  504
  - Game-Playing Bot Tutorial  505

**Appendix A: Installing Third-Party Modules**  507
- The pip Tool  507
- Installing Third-Party Modules  508
- Installing Modules for the Mu Editor  510

**Appendix B: Running Programs**  511
- Running Programs from the Terminal Window  511
- Running Python Programs on Windows  513
- Running Python Programs on macOS  514
- Running Python Programs on Ubuntu Linux  514
- Running Python Programs with Assertions Disabled  515

**Appendix C: Answers to the Practice Questions**  517
- Chapter 1  518
- Chapter 2  518
- Chapter 3  520
- Chapter 4  520
- Chapter 5  521
- Chapter 6  521
- Chapter 7  522
- Chapter 8  523
- Chapter 9  523
- Chapter 10  524
- Chapter 11  524
- Chapter 12  525
- Chapter 13  526
- Chapter 14  527
- Chapter 15  527
- Chapter 16  528
- Chapter 17  528
- Chapter 18  529
- Chapter 19  529
- Chapter 20  529

**Index**  531
