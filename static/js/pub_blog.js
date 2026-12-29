window.onload = function () {
    const {createEditor, createToolbar} = window.wangEditor

    const editorConfig = {
        placeholder: 'Type here...',
        onChange(editor) {
            const html = editor.getHtml()
            console.log('editor content', html)
            // 也可以同步到 <textarea>
        },
    }

    const editor = createEditor({
        selector: '#editor-container',
        html: '<p><br></p>',
        config: editorConfig,
        mode: 'default', // or 'simple'
    })

    const toolbarConfig = {}

    const toolbar = createToolbar({
        editor,
        selector: '#toolbar-container',
        config: toolbarConfig,
        mode: 'default', // or 'simple'
    })

    $("#submit-btn").click(function (event){
        //阻止按钮默认行为
        event.preventDefault();

        let title = $("input[name='title']").val();
        let category = $("#category-select").val();
        let content = editor.getHtml();
        $.ajax('/blog/pub',{
            method: 'POST',
            headers: {'X-CSRFToken': $('input[name=csrfmiddlewaretoken]').val()},
            data:{title, category, content},
            success: function (result) {
                if(result['code'] === 200) {
                    let blog_id = result['data']['blog_id'];
                    window.location.href = '/blog/detail/'+blog_id

                }else{
                    alert(result['message']);
                }
            },
            error: function (error) {
                console.log(error);
            }

        })

    })


}