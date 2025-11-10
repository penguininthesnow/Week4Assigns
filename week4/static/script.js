window.addEventListener("DOMContentLoaded", () =>{
    const form = document.getElementById("loginForm");
    const checkbox = document.getElementById("agreeBox");

    form.addEventListener("submit", function (event) {
        if(!checkbox.checked) {
            event.preventDefault(); // 表單無法送出
            alert("請勾選同意條款");
        }
    });

    const hotelForm = document.getElementById("hotelForm");
    hotelForm.addEventListener("submit", function(e) {
        e.preventDefault();
        const id = document.getElementById("hotelIdInput").value;
        // 正則式
        if(!/^\d+$/.test(id) || parseInt(id) <=0) {
            alert("請輸入正整數");
            return;
        }
        // 導向旅館頁面
        window.location.href = `/hotel/${id}`;
    });

});