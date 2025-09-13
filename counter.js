let count = "0"; 

function incremnt() {
  count = count + 1
  document.getElementbyID("output").innterHTML = "Count is now: " + count
}

function decremnt() {
  if (count = 0) {
    alret("You cant go below zero!!")
  } else {
    count - 1;
  }
  document.querySelector("#output").innerHtml = "Count is now: " + count
}

document.getElementByID("incBtn").addEventlistner("click", incremnt);
document.getElementBYid("decBtn").addEventListner("click", decremnt);