from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        # Get form data
        name = request.form['name']
        email = request.form['email']
        message = request.form['message']

        # Normally, you’d send an email here, but this is a mock
        # Instead, redirect to the success page
        return redirect(url_for('success', username=name))

    return render_template('contact.html')


@app.route('/success/<username>')
def success(username):
    return render_template('success.html', name=username)


if __name__ == '__main__':
    app.run(debug=True)
