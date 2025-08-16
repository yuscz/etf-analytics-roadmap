from flask import Flask
app=Flask(__name__)
@app.get('/health')
def ok(): return {'ok':True}
if __name__=='__main__': app.run(debug=True)
