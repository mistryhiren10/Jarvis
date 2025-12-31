$(document).ready(function () {

    
    $('.text').textillate({
        loop: true,
        sync: true,
        in: {
            effect: "bounceIn",
        },
        out: {
            effect: "bounceOut",
        },

    });

    // Siri configuration
    var siriWave = new SiriWave({
        container: document.getElementById("siri-container"),
        width: 800,
        height: 350,
        style: "ios9",
        amplitude: "1",
        speed: "0.15",
        autostart: true
      });

    
    // mic button click event

    $("#MicBtn").click(function () { 
        $("#Oval").attr("hidden", true);
        $("#SiriWave").attr("hidden", false);
        eel.allCommands(1); // Call the Python function with a default value
    });


    function doc_keyUp(e) {
        // Check for the 'J' key and the Windows key
        if (e.key === 'j' && e.metaKey) { // Use `e.ctrlKey` for Windows machines
            $("#Oval").attr("hidden", true);
            $("#SiriWave").attr("hidden", false);
            eel.allCommands(1); // Call the Python function
        }
    }
    document.addEventListener('keyup', doc_keyUp, false);

    function PlayAssistant(message) {
        if (message != "") {
            $("#Oval").attr("hidden", true);
            $("#SiriWave").attr("hidden", false);
            eel.allCommands(message); // Call the Python function
            $("#chatbox").val(""); // Clear the input box
        }
    }
    
        // send button event handler
 $("#SendBtn").click(function () {
    
            let message = $("#chatbox").val()
            PlayAssistant(message)
        
        });

    function ShowHideButton(message) {
        if (message.length == 0) {
            $("#MicBtn").attr('hidden', false);
            $("#SendBtn").attr('hidden', true);
        }
        else {
            $("#MicBtn").attr('hidden', true);
            $("#SendBtn").attr('hidden', false);
        }
    }
    
    $("#chatbox").keyup(function () {

        let message = $("#chatbox").val();
        ShowHideButton(message)
    
    });
    

     
    eel.expose(senderText);
    function senderText(message) {
        console.log("Message from Python:", message);
        // You can update the UI or perform other actions here
        $("#chatbox").val(message); // Example: Display the message in a chatbox
    }

    eel.expose(showMessageBox);
    function showMessageBox(userInput, systemResponse) {
        alert(`You said: ${userInput}\nSystem responded: ${systemResponse}`);
    }

});