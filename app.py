# #!/usr/bin/env python3

# from flask import Flask, request, jsonify
# from flask_socketio import SocketIO
# from cryptography.hazmat.primitives.ciphers.aead import AESGCM
# from cryptography.hazmat.primitives.kdf.hkdf import HKDF
# from cryptography.hazmat.primitives import hashes
# import oqs  # Real Open Quantum Safe library
# import base64
# import json
# import os
# from datetime import datetime

# # Initialize Flask app
# app = Flask(__name__)
# app.config['SECRET_KEY'] = os.urandom(24)
# socketio = SocketIO(app, cors_allowed_origins="*")

# class RealPostQuantumMessaging:
#     def __init__(self, algorithm="Kyber768"):
#         self.algorithm = algorithm
#         self.sessions = {}
        
#         # Test OQS installation - find the correct API function
#         try:
#             # Just test KEM creation - skip the problematic list function
#             test_kem = oqs.KeyEncapsulation(algorithm)
#             print(f"✅ Successfully initialized {algorithm} from Open Quantum Safe")
            
#             # Try different ways to get available algorithms (optional)
#             available_count = 0
#             try:
#                 # Try various possible function names
#                 if hasattr(oqs, 'get_enabled_KEM_mechanisms'):
#                     available_kems = oqs.get_enabled_KEM_mechanisms()
#                     available_count = len(available_kems)
#                 elif hasattr(oqs, 'get_enabled_kems'):
#                     available_kems = oqs.get_enabled_kems()
#                     available_count = len(available_kems)
#                 elif hasattr(oqs, 'enabled_KEM_mechanisms'):
#                     available_kems = oqs.enabled_KEM_mechanisms()
#                     available_count = len(available_kems)
#                 else:
#                     # Just use a known working algorithm list
#                     available_count = "Unknown (but working)"
#             except:
#                 available_count = "Unknown (but working)"
            
#             print(f"✅ Available KEM algorithms: {available_count}")
#             print(f"✅ OQS is working correctly!")
            
#         except Exception as e:
#             print(f"❌ OQS initialization failed: {e}")
#             raise
    
#     def generate_keypair(self, user_id):
#         """Generate real Kyber keypair using OQS library"""
#         try:
#             # Create KEM instance
#             kem = oqs.KeyEncapsulation(self.algorithm)
            
#             # Generate keypair
#             public_key = kem.generate_keypair()
            
#             # Store session
#             self.sessions[user_id] = {
#                 'kem': kem,
#                 'public_key': public_key
#             }
            
#             print(f"🔑 Generated {self.algorithm} keypair for user '{user_id}'")
#             print(f"📊 Public key size: {len(public_key)} bytes")
            
#             return {
#                 'public_key': base64.b64encode(public_key).decode(),
#                 'algorithm': self.algorithm,
#                 'public_key_size': len(public_key),
#                 'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
#                 'security_level': 'NIST Level 3 (AES-192 equivalent)'
#             }
            
#         except Exception as e:
#             raise Exception(f"Real Kyber keypair generation failed: {str(e)}")
    
#     def perform_key_exchange(self, sender_id, receiver_id, receiver_public_key_b64):
#         """Perform real KEM key exchange using OQS"""
#         try:
#             # Decode receiver's public key
#             receiver_public_key = base64.b64decode(receiver_public_key_b64.encode())
            
#             # Create KEM instance for encapsulation
#             kem = oqs.KeyEncapsulation(self.algorithm)
            
#             # Perform encapsulation (generate shared secret + ciphertext)
#             ciphertext, shared_secret = kem.encap_secret(receiver_public_key)
            
#             # Store sender's session
#             if sender_id not in self.sessions:
#                 self.sessions[sender_id] = {}
#             self.sessions[sender_id]['shared_secret'] = shared_secret
            
#             print(f"🤝 Performed KEM encapsulation: {sender_id} → {receiver_id}")
#             print(f"📊 Ciphertext size: {len(ciphertext)} bytes")
#             print(f"🔐 Shared secret size: {len(shared_secret)} bytes")
            
#             # Now perform decapsulation on receiver side
#             if receiver_id in self.sessions and 'kem' in self.sessions[receiver_id]:
#                 receiver_shared_secret = self.sessions[receiver_id]['kem'].decap_secret(ciphertext)
#                 self.sessions[receiver_id]['shared_secret'] = receiver_shared_secret
                
#                 # Verify secrets match
#                 if shared_secret == receiver_shared_secret:
#                     print("✅ Key exchange successful - shared secrets match!")
#                 else:
#                     print("❌ Key exchange failed - secrets don't match!")
            
#             return {
#                 'ciphertext': base64.b64encode(ciphertext).decode(),
#                 'shared_secret_preview': base64.b64encode(shared_secret[:8]).decode() + '...',
#                 'algorithm': self.algorithm,
#                 'ciphertext_size': len(ciphertext),
#                 'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
#                 'status': 'Key exchange completed successfully'
#             }
            
#         except Exception as e:
#             raise Exception(f"Real KEM key exchange failed: {str(e)}")
    
#     def encrypt_message(self, user_id, message):
#         """Encrypt message using AES-256-GCM with HKDF-derived key"""
#         try:
#             if user_id not in self.sessions or 'shared_secret' not in self.sessions[user_id]:
#                 raise Exception("No shared secret available - perform key exchange first")
            
#             shared_secret = self.sessions[user_id]['shared_secret']
            
#             # Derive AES key from shared secret using HKDF
#             hkdf = HKDF(
#                 algorithm=hashes.SHA256(),
#                 length=32,  # 256-bit key for AES-256
#                 salt=None,
#                 info=b'PostQuantum-SecureMessaging-v1.0'
#             )
#             aes_key = hkdf.derive(shared_secret)
            
#             # Generate random nonce
#             nonce = os.urandom(12)  # 96-bit nonce for GCM mode
            
#             # Encrypt with AES-256-GCM (provides confidentiality + authentication)
#             aesgcm = AESGCM(aes_key)
#             ciphertext = aesgcm.encrypt(nonce, message.encode('utf-8'), None)
            
#             print(f"🔒 Encrypted message for user '{user_id}' ({len(message)} chars → {len(ciphertext)} bytes)")
            
#             return {
#                 'nonce': base64.b64encode(nonce).decode(),
#                 'ciphertext': base64.b64encode(ciphertext).decode(),
#                 'algorithm': 'AES-256-GCM',
#                 'kem_algorithm': self.algorithm,
#                 'message_length': len(message),
#                 'ciphertext_length': len(ciphertext),
#                 'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
#             }
            
#         except Exception as e:
#             raise Exception(f"Message encryption failed: {str(e)}")
    
#     def decrypt_message(self, user_id, encrypted_data):
#         """Decrypt message using AES-256-GCM"""
#         try:
#             if user_id not in self.sessions or 'shared_secret' not in self.sessions[user_id]:
#                 raise Exception("No shared secret available - perform key exchange first")
            
#             shared_secret = self.sessions[user_id]['shared_secret']
            
#             # Derive same AES key using HKDF
#             hkdf = HKDF(
#                 algorithm=hashes.SHA256(),
#                 length=32,
#                 salt=None,
#                 info=b'PostQuantum-SecureMessaging-v1.0'
#             )
#             aes_key = hkdf.derive(shared_secret)
            
#             # Extract components
#             nonce = base64.b64decode(encrypted_data['nonce'])
#             ciphertext = base64.b64decode(encrypted_data['ciphertext'])
            
#             # Decrypt with AES-256-GCM
#             aesgcm = AESGCM(aes_key)
#             plaintext = aesgcm.decrypt(nonce, ciphertext, None)
            
#             decrypted_message = plaintext.decode('utf-8')
#             print(f"🔓 Successfully decrypted message for user '{user_id}' ({len(decrypted_message)} chars)")
            
#             return {
#                 'message': decrypted_message,
#                 'algorithm': encrypted_data.get('algorithm', 'AES-256-GCM'),
#                 'kem_algorithm': encrypted_data.get('kem_algorithm', self.algorithm),
#                 'timestamp': encrypted_data.get('timestamp', 'Unknown'),
#                 'status': 'Decryption successful'
#             }
            
#         except Exception as e:
#             raise Exception(f"Message decryption failed: {str(e)}")

# # Initialize the real post-quantum messaging system
# try:
#     pq_messaging = RealPostQuantumMessaging("Kyber768")
#     print("🚀 Real Post-Quantum Messaging System initialized successfully!")
#     print("🔒 Using genuine Open Quantum Safe (OQS) library")
#     print("🔐 Algorithm: Kyber-768 KEM + AES-256-GCM encryption")
# except Exception as e:
#     print(f"❌ Failed to initialize Post-Quantum system: {e}")
#     # Don't exit, try to continue with basic functionality
#     pq_messaging = None
#     print("⚠️ Continuing without OQS - check your installation")

# # Beautiful web interface (same as you liked before!)
# @app.route('/')
# def index():
#     return '''<!DOCTYPE html>
# <html lang="en">
# <head>
#     <meta charset="UTF-8">
#     <meta name="viewport" content="width=device-width, initial-scale=1.0">
#     <title>Post-Quantum Secure Messaging</title>
#     <style>
#         * {
#             margin: 0;
#             padding: 0;
#             box-sizing: border-box;
#         }

#         body {
#             font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
#             background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
#             min-height: 100vh;
#             padding: 20px;
#         }

#         .container {
#             max-width: 1200px;
#             margin: 0 auto;
#             background: rgba(255, 255, 255, 0.95);
#             border-radius: 20px;
#             box-shadow: 0 20px 40px rgba(0, 0, 0, 0.1);
#             overflow: hidden;
#         }

#         .header {
#             background: linear-gradient(135deg, #2c3e50, #34495e);
#             color: white;
#             padding: 30px;
#             text-align: center;
#         }

#         .header h1 {
#             font-size: 2.5em;
#             margin-bottom: 10px;
#             text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.3);
#         }

#         .subtitle {
#             font-size: 1.1em;
#             opacity: 0.9;
#         }

#         .main-content {
#             display: grid;
#             grid-template-columns: 1fr 1fr;
#             gap: 30px;
#             padding: 30px;
#         }

#         .panel {
#             background: white;
#             border-radius: 15px;
#             padding: 25px;
#             box-shadow: 0 10px 30px rgba(0, 0, 0, 0.1);
#             border: 1px solid #e0e0e0;
#         }

#         .panel h2 {
#             color: #2c3e50;
#             margin-bottom: 20px;
#             font-size: 1.5em;
#             border-bottom: 3px solid #3498db;
#             padding-bottom: 10px;
#         }

#         .user-section {
#             margin-bottom: 30px;
#         }

#         .user-header {
#             background: linear-gradient(135deg, #3498db, #2980b9);
#             color: white;
#             padding: 15px;
#             border-radius: 10px;
#             text-align: center;
#             margin-bottom: 15px;
#         }

#         .key-display {
#             background: #f8f9fa;
#             border: 2px solid #e9ecef;
#             border-radius: 8px;
#             padding: 15px;
#             font-family: 'Courier New', monospace;
#             font-size: 12px;
#             word-break: break-all;
#             max-height: 150px;
#             overflow-y: auto;
#             margin-bottom: 15px;
#         }

#         .button {
#             background: linear-gradient(135deg, #3498db, #2980b9);
#             color: white;
#             border: none;
#             padding: 12px 25px;
#             border-radius: 8px;
#             cursor: pointer;
#             font-size: 14px;
#             font-weight: 600;
#             transition: all 0.3s ease;
#             margin: 5px;
#         }

#         .button:hover {
#             transform: translateY(-2px);
#             box-shadow: 0 5px 15px rgba(52, 152, 219, 0.3);
#         }

#         .button.success {
#             background: linear-gradient(135deg, #27ae60, #2ecc71);
#         }

#         .button.danger {
#             background: linear-gradient(135deg, #e74c3c, #c0392b);
#         }

#         .message-area {
#             width: 100%;
#             min-height: 120px;
#             padding: 15px;
#             border: 2px solid #e9ecef;
#             border-radius: 8px;
#             font-size: 14px;
#             resize: vertical;
#             margin-bottom: 15px;
#         }

#         .message-area:focus {
#             outline: none;
#             border-color: #3498db;
#         }

#         .status {
#             padding: 15px;
#             border-radius: 8px;
#             margin-bottom: 15px;
#             font-weight: 500;
#         }

#         .status.success {
#             background: #d4edda;
#             color: #155724;
#             border: 1px solid #c3e6cb;
#         }

#         .status.error {
#             background: #f8d7da;
#             color: #721c24;
#             border: 1px solid #f5c6cb;
#         }

#         .status.info {
#             background: #d1ecf1;
#             color: #0c5460;
#             border: 1px solid #bee5eb;
#         }

#         .quantum-badge {
#             background: linear-gradient(135deg, #8e44ad, #9b59b6);
#             color: white;
#             padding: 5px 15px;
#             border-radius: 20px;
#             font-size: 12px;
#             font-weight: bold;
#             display: inline-block;
#             margin: 5px;
#         }

#         .security-info {
#             background: linear-gradient(135deg, #e8f5e8, #f0f8f0);
#             border: 2px solid #27ae60;
#             border-radius: 10px;
#             padding: 20px;
#             margin-top: 20px;
#         }

#         .security-info h3 {
#             color: #27ae60;
#             margin-bottom: 10px;
#         }

#         .algorithm-info {
#             display: flex;
#             justify-content: space-around;
#             margin-top: 20px;
#             flex-wrap: wrap;
#         }

#         .hidden {
#             display: none;
#         }

#         @media (max-width: 768px) {
#             .main-content {
#                 grid-template-columns: 1fr;
#                 gap: 20px;
#                 padding: 20px;
#             }
            
#             .header h1 {
#                 font-size: 2em;
#             }
#         }
#     </style>
# </head>
# <body>
#     <div class="container">
#         <div class="header">
#             <h1>🔐 Post-Quantum Secure Messaging</h1>
#             <p class="subtitle">Real Quantum-Resistant Communication using Open Quantum Safe</p>
#             <div class="algorithm-info">
#                 <span class="quantum-badge">Real Kyber-768 KEM</span>
#                 <span class="quantum-badge">AES-256-GCM</span>
#                 <span class="quantum-badge">NIST PQC Standard</span>
#                 <span class="quantum-badge">OQS Library</span>
#             </div>
#         </div>

#         <div class="main-content">
#             <!-- Alice Section -->
#             <div class="panel">
#                 <div class="user-section">
#                     <div class="user-header">
#                         <h2>👩‍💻 Alice (Sender)</h2>
#                     </div>
                    
#                     <div class="status info">
#                         <strong>Status:</strong> <span id="alice-status">Ready to generate real Kyber keys</span>
#                     </div>

#                     <button class="button" onclick="generateAliceKeys()">🔑 Generate Real Kyber Keypair</button>
                    
#                     <div id="alice-keys" class="hidden">
#                         <h4>Public Key (Share with Bob):</h4>
#                         <div class="key-display" id="alice-public-key"></div>
#                         <div id="alice-key-info" class="status success"></div>
                        
#                         <h4>Compose Message:</h4>
#                         <textarea class="message-area" id="alice-message" placeholder="Type your secure message here..."></textarea>
#                         <button class="button success" onclick="encryptMessage()">🔒 Encrypt & Send</button>
#                     </div>

#                     <div id="alice-encrypted" class="hidden">
#                         <h4>Encrypted Message:</h4>
#                         <div class="key-display" id="encrypted-message"></div>
#                         <button class="button" onclick="copyEncrypted()">📋 Copy Encrypted Message</button>
#                     </div>
#                 </div>
#             </div>

#             <!-- Bob Section -->
#             <div class="panel">
#                 <div class="user-section">
#                     <div class="user-header">
#                         <h2>👨‍💻 Bob (Receiver)</h2>
#                     </div>
                    
#                     <div class="status info">
#                         <strong>Status:</strong> <span id="bob-status">Waiting for Alice's public key</span>
#                     </div>

#                     <div id="bob-key-exchange">
#                         <h4>Alice's Public Key:</h4>
#                         <textarea class="message-area" id="bob-alice-public" placeholder="Paste Alice's public key here..."></textarea>
#                         <button class="button" onclick="performKeyExchange()">🤝 Perform Real Key Exchange</button>
#                     </div>

#                     <div id="bob-exchange-result" class="hidden">
#                         <h4>Key Exchange Completed:</h4>
#                         <div id="exchange-info" class="status success"></div>
#                     </div>

#                     <div id="bob-decryption" class="hidden">
#                         <h4>Encrypted Message from Alice:</h4>
#                         <textarea class="message-area" id="encrypted-input" placeholder="Paste encrypted message here..."></textarea>
#                         <button class="button success" onclick="decryptMessage()">🔓 Decrypt Message</button>
                        
#                         <div id="decrypted-result" class="hidden">
#                             <h4>Decrypted Message:</h4>
#                             <div class="status success">
#                                 <div id="decrypted-message"></div>
#                             </div>
#                         </div>
#                     </div>
#                 </div>
#             </div>
#         </div>

#         <div class="security-info">
#             <h3>🛡️ Real Post-Quantum Security Features</h3>
#             <p><strong>Authentic OQS Implementation:</strong> Using the genuine Open Quantum Safe library</p>
#             <p><strong>Kyber-768:</strong> NIST-standardized lattice-based KEM resistant to quantum attacks</p>
#             <p><strong>AES-256-GCM:</strong> Symmetric encryption with authentication for message security</p>
#             <p><strong>HKDF:</strong> Cryptographically secure key derivation from shared secrets</p>
#             <p><strong>Security Level:</strong> NIST Level 3 (equivalent to AES-192, quantum-resistant)</p>
#         </div>
#     </div>

#     <script>
#         let aliceData = null;
#         let keyExchangeComplete = false;

#         async function generateAliceKeys() {
#             try {
#                 document.getElementById('alice-status').textContent = 'Generating real Kyber keys...';
                
#                 const response = await fetch('/api/generate-keys/alice', { method: 'POST' });
#                 const data = await response.json();
                
#                 if (data.status === 'success') {
#                     aliceData = data;
#                     document.getElementById('alice-public-key').textContent = data.public_key;
#                     document.getElementById('alice-key-info').innerHTML = 
#                         `<strong>Algorithm:</strong> ${data.algorithm}<br>
#                          <strong>Public Key Size:</strong> ${data.public_key_size} bytes<br>
#                          <strong>Security Level:</strong> ${data.security_level}<br>
#                          <strong>Generated:</strong> ${data.timestamp}`;
                    
#                     document.getElementById('alice-keys').classList.remove('hidden');
#                     document.getElementById('alice-status').textContent = 'Real Kyber keypair generated successfully!';
                    
#                     // Auto-fill Bob's field for convenience
#                     document.getElementById('bob-alice-public').value = data.public_key;
#                 } else {
#                     document.getElementById('alice-status').textContent = 'Error: ' + data.message;
#                 }
#             } catch (error) {
#                 document.getElementById('alice-status').textContent = 'Network error: ' + error.message;
#             }
#         }

#         async function performKeyExchange() {
#             const alicePublicKey = document.getElementById('bob-alice-public').value;
            
#             if (!alicePublicKey) {
#                 alert('Please paste Alice\\'s public key first!');
#                 return;
#             }

#             try {
#                 document.getElementById('bob-status').textContent = 'Performing real Kyber key exchange...';
                
#                 const response = await fetch('/api/key-exchange/bob', {
#                     method: 'POST',
#                     headers: { 'Content-Type': 'application/json' },
#                     body: JSON.stringify({ alice_public_key: alicePublicKey })
#                 });
                
#                 const data = await response.json();
                
#                 if (data.status === 'success') {
#                     keyExchangeComplete = true;
#                     document.getElementById('exchange-info').innerHTML = 
#                         `<strong>Algorithm:</strong> ${data.algorithm}<br>
#                          <strong>Ciphertext Size:</strong> ${data.ciphertext_size} bytes<br>
#                          <strong>Status:</strong> ${data.status}<br>
#                          <strong>Completed:</strong> ${data.timestamp}`;
                    
#                     document.getElementById('bob-exchange-result').classList.remove('hidden');
#                     document.getElementById('bob-decryption').classList.remove('hidden');
#                     document.getElementById('bob-status').textContent = 'Real key exchange completed successfully!';
#                 } else {
#                     document.getElementById('bob-status').textContent = 'Error: ' + data.message;
#                 }
#             } catch (error) {
#                 document.getElementById('bob-status').textContent = 'Network error: ' + error.message;
#             }
#         }

#         async function encryptMessage() {
#             const message = document.getElementById('alice-message').value;
            
#             if (!message) {
#                 alert('Please enter a message to encrypt!');
#                 return;
#             }

#             if (!keyExchangeComplete) {
#                 alert('Key exchange must be completed first!');
#                 return;
#             }

#             try {
#                 const response = await fetch('/api/encrypt/alice', {
#                     method: 'POST',
#                     headers: { 'Content-Type': 'application/json' },
#                     body: JSON.stringify({ message: message })
#                 });
                
#                 const data = await response.json();
                
#                 if (data.status === 'success') {
#                     const encryptedStr = JSON.stringify(data.encrypted_data, null, 2);
#                     document.getElementById('encrypted-message').textContent = encryptedStr;
#                     document.getElementById('alice-encrypted').classList.remove('hidden');
                    
#                     // Auto-fill Bob's decryption field
#                     document.getElementById('encrypted-input').value = encryptedStr;
#                 } else {
#                     alert('Encryption error: ' + data.message);
#                 }
#             } catch (error) {
#                 alert('Network error: ' + error.message);
#             }
#         }

#         async function decryptMessage() {
#             const encryptedInput = document.getElementById('encrypted-input').value;
            
#             if (!encryptedInput) {
#                 alert('Please paste the encrypted message!');
#                 return;
#             }

#             try {
#                 const encryptedData = JSON.parse(encryptedInput);
                
#                 const response = await fetch('/api/decrypt/bob', {
#                     method: 'POST',
#                     headers: { 'Content-Type': 'application/json' },
#                     body: JSON.stringify({ encrypted_data: encryptedData })
#                 });
                
#                 const data = await response.json();
                
#                 if (data.status === 'success') {
#                     document.getElementById('decrypted-message').innerHTML = 
#                         `<strong>Message:</strong> "${data.message}"<br>
#                          <strong>Encryption:</strong> ${data.algorithm}<br>
#                          <strong>KEM:</strong> ${data.kem_algorithm}<br>
#                          <strong>Status:</strong> ${data.status}`;
                    
#                     document.getElementById('decrypted-result').classList.remove('hidden');
#                 } else {
#                     alert('Decryption error: ' + data.message);
#                 }
                
#             } catch (error) {
#                 alert('Error processing encrypted message: ' + error.message);
#             }
#         }

#         function copyEncrypted() {
#             const encryptedText = document.getElementById('encrypted-message').textContent;
#             navigator.clipboard.writeText(encryptedText).then(() => {
#                 alert('Encrypted message copied to clipboard!');
#             });
#         }

#         // Initialize
#         console.log('🔐 Real Post-Quantum Secure Messaging System loaded!');
#         console.log('🔒 Using genuine Open Quantum Safe (OQS) library');
#     </script>
# </body>
# </html>'''

# # API Routes
# @app.route('/api/generate-keys/<user_id>', methods=['POST'])
# def generate_keys(user_id):
#     if not pq_messaging:
#         return jsonify({'status': 'error', 'message': 'OQS system not initialized'})
#     try:
#         result = pq_messaging.generate_keypair(user_id)
#         return jsonify({'status': 'success', **result})
#     except Exception as e:
#         return jsonify({'status': 'error', 'message': str(e)})

# @app.route('/api/key-exchange/<user_id>', methods=['POST'])
# def key_exchange(user_id):
#     if not pq_messaging:
#         return jsonify({'status': 'error', 'message': 'OQS system not initialized'})
#     try:
#         data = request.get_json()
#         alice_public_key = data.get('alice_public_key')
        
#         if not alice_public_key:
#             return jsonify({'status': 'error', 'message': 'Alice public key required'})
        
#         result = pq_messaging.perform_key_exchange('bob', 'alice', alice_public_key)
#         return jsonify({'status': 'success', **result})
#     except Exception as e:
#         return jsonify({'status': 'error', 'message': str(e)})

# @app.route('/api/encrypt/<user_id>', methods=['POST'])
# def encrypt_message(user_id):
#     if not pq_messaging:
#         return jsonify({'status': 'error', 'message': 'OQS system not initialized'})
#     try:
#         data = request.get_json()
#         message = data.get('message')
        
#         if not message:
#             return jsonify({'status': 'error', 'message': 'Message required'})
        
#         result = pq_messaging.encrypt_message(user_id, message)
#         return jsonify({'status': 'success', 'encrypted_data': result})
#     except Exception as e:
#         return jsonify({'status': 'error', 'message': str(e)})

# @app.route('/api/decrypt/<user_id>', methods=['POST'])
# def decrypt_message(user_id):
#     if not pq_messaging:
#         return jsonify({'status': 'error', 'message': 'OQS system not initialized'})
#     try:
#         data = request.get_json()
#         encrypted_data = data.get('encrypted_data')
        
#         if not encrypted_data:
#             return jsonify({'status': 'error', 'message': 'Encrypted data required'})
        
#         result = pq_messaging.decrypt_message(user_id, encrypted_data)
#         return jsonify({'status': 'success', **result})
#     except Exception as e:
#         return jsonify({'status': 'error', 'message': str(e)})

# if __name__ == '__main__':
#     print("=" * 60)
#     if pq_messaging:
#         print("🚀 REAL POST-QUANTUM SECURE MESSAGING SERVER")
#         print("🔒 Using genuine Open Quantum Safe (OQS) library")
#         print("🔐 Algorithm: Kyber-768 KEM + AES-256-GCM encryption")
#     else:
#         print("⚠️ POST-QUANTUM MESSAGING SERVER (OQS Issue)")
#         print("🔧 Check OQS installation and try again")
#     print("🌐 Server: http://localhost:5000")
#     print("📱 Interface: Same beautiful design you loved!")
#     print("=" * 60)
    
#     app.run(debug=True, host='0.0.0.0', port=5000)

#!/usr/bin/env python3

from flask import Flask, request, jsonify
import oqs
import base64
import json
import os
from datetime import datetime
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives import hashes

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'

# Global storage for sessions
SESSIONS = {}

def log(message):
    """Simple logging function"""
    print(f"[{datetime.now().strftime('%H:%M:%S')}] {message}")

class PostQuantumSystem:
    def __init__(self):
        try:
            # Test OQS installation
            test_kem = oqs.KeyEncapsulation("Kyber768")
            log("✅ OQS System initialized successfully")
            self.working = True
        except Exception as e:
            log(f"❌ OQS failed: {e}")
            self.working = False
    
    def generate_keypair(self, user_id):
        if not self.working:
            raise Exception("OQS system not working")
        
        try:
            kem = oqs.KeyEncapsulation("Kyber768")
            public_key = kem.generate_keypair()
            
            # Store in global sessions
            SESSIONS[user_id] = {
                'kem': kem,
                'public_key': public_key
            }
            
            log(f"🔑 Generated keys for {user_id} - PK size: {len(public_key)} bytes")
            
            return {
                'public_key': base64.b64encode(public_key).decode(),
                'algorithm': 'Kyber768',
                'public_key_size': len(public_key),
                'timestamp': datetime.now().isoformat(),
                'user_id': user_id
            }
            
        except Exception as e:
            log(f"❌ Key generation failed: {e}")
            raise
    
    def perform_exchange(self, bob_id, alice_public_key_b64):
        if not self.working:
            raise Exception("OQS system not working")
        
        try:
            # Decode Alice's public key
            alice_public_key = base64.b64decode(alice_public_key_b64)
            
            # Bob creates KEM and encapsulates secret
            bob_kem = oqs.KeyEncapsulation("Kyber768")
            ciphertext, shared_secret = bob_kem.encap_secret(alice_public_key)
            
            # Store Bob's shared secret
            if bob_id not in SESSIONS:
                SESSIONS[bob_id] = {}
            SESSIONS[bob_id]['shared_secret'] = shared_secret
            SESSIONS[bob_id]['ciphertext'] = ciphertext
            
            # Alice decapsulates (if Alice exists in sessions)
            if 'alice' in SESSIONS and 'kem' in SESSIONS['alice']:
                alice_shared_secret = SESSIONS['alice']['kem'].decap_secret(ciphertext)
                SESSIONS['alice']['shared_secret'] = alice_shared_secret
                
                # Verify
                if shared_secret == alice_shared_secret:
                    log("✅ Key exchange successful - secrets match!")
                else:
                    log("❌ Key exchange failed - secrets don't match!")
            
            log(f"🤝 Key exchange completed for {bob_id}")
            
            return {
                'algorithm': 'Kyber768',
                'ciphertext_size': len(ciphertext),
                'shared_secret_preview': base64.b64encode(shared_secret[:4]).decode() + '...',
                'timestamp': datetime.now().isoformat(),
                'status': 'Key exchange completed successfully'
            }
            
        except Exception as e:
            log(f"❌ Key exchange failed: {e}")
            raise
    
    def encrypt_message(self, user_id, message):
        if not self.working:
            raise Exception("OQS system not working")
        
        if user_id not in SESSIONS or 'shared_secret' not in SESSIONS[user_id]:
            raise Exception("No shared secret - perform key exchange first")
        
        try:
            shared_secret = SESSIONS[user_id]['shared_secret']
            
            # Derive AES key
            hkdf = HKDF(
                algorithm=hashes.SHA256(),
                length=32,
                salt=None,
                info=b'PQ-Messaging-v1'
            )
            aes_key = hkdf.derive(shared_secret)
            
            # Encrypt
            nonce = os.urandom(12)
            aesgcm = AESGCM(aes_key)
            ciphertext = aesgcm.encrypt(nonce, message.encode(), None)
            
            log(f"🔒 Encrypted message for {user_id}")
            
            return {
                'nonce': base64.b64encode(nonce).decode(),
                'ciphertext': base64.b64encode(ciphertext).decode(),
                'algorithm': 'AES-256-GCM',
                'timestamp': datetime.now().isoformat()
            }
            
        except Exception as e:
            log(f"❌ Encryption failed: {e}")
            raise
    
    def decrypt_message(self, user_id, encrypted_data):
        if not self.working:
            raise Exception("OQS system not working")
        
        if user_id not in SESSIONS or 'shared_secret' not in SESSIONS[user_id]:
            raise Exception("No shared secret - perform key exchange first")
        
        try:
            shared_secret = SESSIONS[user_id]['shared_secret']
            
            # Derive same AES key
            hkdf = HKDF(
                algorithm=hashes.SHA256(),
                length=32,
                salt=None,
                info=b'PQ-Messaging-v1'
            )
            aes_key = hkdf.derive(shared_secret)
            
            # Decrypt
            nonce = base64.b64decode(encrypted_data['nonce'])
            ciphertext = base64.b64decode(encrypted_data['ciphertext'])
            
            aesgcm = AESGCM(aes_key)
            plaintext = aesgcm.decrypt(nonce, ciphertext, None)
            
            message = plaintext.decode()
            log(f"🔓 Decrypted message for {user_id}: '{message[:20]}...'")
            
            return {
                'message': message,
                'algorithm': encrypted_data.get('algorithm', 'AES-256-GCM'),
                'timestamp': encrypted_data.get('timestamp', 'Unknown')
            }
            
        except Exception as e:
            log(f"❌ Decryption failed: {e}")
            raise

# Initialize system
pq_system = PostQuantumSystem()

# Routes
@app.route('/')
def home():
    return '''<!DOCTYPE html>
<html>
<head>
    <title>Post-Quantum Secure Messaging - WORKING VERSION</title>
    <style>
        body { font-family: Arial, sans-serif; background: linear-gradient(135deg, #667eea, #764ba2); margin: 0; padding: 20px; min-height: 100vh; }
        .container { max-width: 1200px; margin: 0 auto; background: white; border-radius: 20px; box-shadow: 0 20px 40px rgba(0,0,0,0.1); overflow: hidden; }
        .header { background: linear-gradient(135deg, #2c3e50, #34495e); color: white; padding: 30px; text-align: center; }
        .header h1 { margin: 0; font-size: 2.5em; }
        .content { display: grid; grid-template-columns: 1fr 1fr; gap: 30px; padding: 30px; }
        .panel { background: #f8f9fa; border-radius: 15px; padding: 25px; border: 2px solid #e9ecef; }
        .user-header { background: linear-gradient(135deg, #3498db, #2980b9); color: white; padding: 15px; border-radius: 10px; text-align: center; margin-bottom: 15px; }
        .btn { background: linear-gradient(135deg, #3498db, #2980b9); color: white; border: none; padding: 12px 20px; border-radius: 8px; cursor: pointer; font-weight: bold; margin: 5px 0; transition: all 0.3s; }
        .btn:hover { transform: translateY(-2px); box-shadow: 0 5px 15px rgba(52,152,219,0.3); }
        .btn-success { background: linear-gradient(135deg, #27ae60, #2ecc71); }
        .textarea { width: 100%; min-height: 100px; padding: 10px; border: 2px solid #e9ecef; border-radius: 8px; margin: 10px 0; font-size: 14px; }
        .output { background: #f8f9fa; border: 2px solid #e9ecef; border-radius: 8px; padding: 15px; font-family: monospace; font-size: 12px; word-break: break-all; max-height: 120px; overflow-y: auto; margin: 10px 0; }
        .status { padding: 10px; border-radius: 5px; margin: 10px 0; font-weight: bold; }
        .status-success { background: #d4edda; color: #155724; }
        .status-error { background: #f8d7da; color: #721c24; }
        .status-info { background: #d1ecf1; color: #0c5460; }
        .hidden { display: none; }
        .badge { background: #8e44ad; color: white; padding: 5px 10px; border-radius: 15px; font-size: 11px; margin: 3px; display: inline-block; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🔐 Post-Quantum Secure Messaging</h1>
            <p>Working Version with Real OQS Integration</p>
            <div>
                <span class="badge">Kyber-768 KEM</span>
                <span class="badge">AES-256-GCM</span>
                <span class="badge">Real OQS Library</span>
            </div>
        </div>
        
        <div class="content">
            <!-- Alice Panel -->
            <div class="panel">
                <div class="user-header">
                    <h2>👩‍💻 Alice (Sender)</h2>
                </div>
                
                <div id="alice-status" class="status status-info">Ready to generate Kyber keys</div>
                
                <button class="btn" onclick="generateAliceKeys()">🔑 Generate Kyber Keypair</button>
                
                <div id="alice-keys" class="hidden">
                    <h4>Public Key:</h4>
                    <div id="alice-public-key" class="output"></div>
                    
                    <h4>Message:</h4>
                    <textarea id="alice-message" class="textarea" placeholder="Type your secret message..."></textarea>
                    <button class="btn btn-success" onclick="encryptMessage()">🔒 Encrypt Message</button>
                    
                    <div id="alice-encrypted" class="hidden">
                        <h4>Encrypted Data:</h4>
                        <div id="encrypted-output" class="output"></div>
                    </div>
                </div>
            </div>
            
            <!-- Bob Panel -->
            <div class="panel">
                <div class="user-header">
                    <h2>👨‍💻 Bob (Receiver)</h2>
                </div>
                
                <div id="bob-status" class="status status-info">Waiting for Alice's public key</div>
                
                <h4>Alice's Public Key:</h4>
                <textarea id="bob-alice-key" class="textarea" placeholder="Paste Alice's public key here..."></textarea>
                <button class="btn" onclick="performKeyExchange()">🤝 Key Exchange</button>
                
                <div id="bob-exchange" class="hidden">
                    <div class="status status-success">Key exchange completed!</div>
                    
                    <h4>Encrypted Message:</h4>
                    <textarea id="bob-encrypted-input" class="textarea" placeholder="Paste encrypted message..."></textarea>
                    <button class="btn btn-success" onclick="decryptMessage()">🔓 Decrypt Message</button>
                    
                    <div id="bob-decrypted" class="hidden">
                        <h4>Decrypted Message:</h4>
                        <div id="decrypted-output" class="status status-success"></div>
                    </div>
                </div>
            </div>
        </div>
        
        <div style="padding: 20px; text-align: center; background: #ecf0f1;">
            <p><strong>Status:</strong> Using real Open Quantum Safe library with Kyber-768 post-quantum cryptography</p>
        </div>
    </div>

    <script>
        let aliceKeys = null;
        let keyExchangeDone = false;

        // Debug function
        function debugLog(message) {
            console.log(`[DEBUG] ${new Date().toTimeString().substr(0,8)} - ${message}`);
        }

        async function generateAliceKeys() {
            debugLog('Starting Alice key generation...');
            
            try {
                document.getElementById('alice-status').innerHTML = '⏳ Generating Kyber keys...';
                document.getElementById('alice-status').className = 'status status-info';
                
                const response = await fetch('/api/keys/alice', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' }
                });
                
                debugLog(`Key generation response status: ${response.status}`);
                
                if (!response.ok) {
                    throw new Error(`HTTP ${response.status}: ${response.statusText}`);
                }
                
                const data = await response.json();
                debugLog('Key generation response data:', data);
                
                if (data.success) {
                    aliceKeys = data.data;
                    document.getElementById('alice-public-key').textContent = data.data.public_key;
                    document.getElementById('alice-keys').classList.remove('hidden');
                    document.getElementById('alice-status').innerHTML = `✅ Keys generated! (${data.data.public_key_size} bytes)`;
                    document.getElementById('alice-status').className = 'status status-success';
                    
                    // Auto-fill Bob's field
                    document.getElementById('bob-alice-key').value = data.data.public_key;
                    
                    debugLog('Alice keys generated successfully');
                } else {
                    throw new Error(data.error || 'Unknown error');
                }
                
            } catch (error) {
                debugLog(`Key generation error: ${error.message}`);
                document.getElementById('alice-status').innerHTML = `❌ Error: ${error.message}`;
                document.getElementById('alice-status').className = 'status status-error';
            }
        }

        async function performKeyExchange() {
            debugLog('Starting key exchange...');
            
            const alicePublicKey = document.getElementById('bob-alice-key').value.trim();
            if (!alicePublicKey) {
                alert('Please paste Alice\\'s public key first!');
                return;
            }
            
            try {
                document.getElementById('bob-status').innerHTML = '⏳ Performing key exchange...';
                document.getElementById('bob-status').className = 'status status-info';
                
                const response = await fetch('/api/exchange/bob', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ alice_public_key: alicePublicKey })
                });
                
                debugLog(`Key exchange response status: ${response.status}`);
                
                if (!response.ok) {
                    throw new Error(`HTTP ${response.status}: ${response.statusText}`);
                }
                
                const data = await response.json();
                debugLog('Key exchange response data:', data);
                
                if (data.success) {
                    keyExchangeDone = true;
                    document.getElementById('bob-exchange').classList.remove('hidden');
                    document.getElementById('bob-status').innerHTML = `✅ Key exchange completed! (${data.data.ciphertext_size} bytes)`;
                    document.getElementById('bob-status').className = 'status status-success';
                    
                    debugLog('Key exchange completed successfully');
                } else {
                    throw new Error(data.error || 'Unknown error');
                }
                
            } catch (error) {
                debugLog(`Key exchange error: ${error.message}`);
                document.getElementById('bob-status').innerHTML = `❌ Error: ${error.message}`;
                document.getElementById('bob-status').className = 'status status-error';
            }
        }

        async function encryptMessage() {
            debugLog('Starting encryption...');
            
            const message = document.getElementById('alice-message').value.trim();
            if (!message) {
                alert('Please enter a message to encrypt!');
                return;
            }
            
            if (!keyExchangeDone) {
                alert('Please complete the key exchange first!');
                return;
            }
            
            try {
                const response = await fetch('/api/encrypt/alice', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ message: message })
                });
                
                debugLog(`Encryption response status: ${response.status}`);
                
                if (!response.ok) {
                    throw new Error(`HTTP ${response.status}: ${response.statusText}`);
                }
                
                const data = await response.json();
                debugLog('Encryption response data:', data);
                
                if (data.success) {
                    const encryptedStr = JSON.stringify(data.data, null, 2);
                    document.getElementById('encrypted-output').textContent = encryptedStr;
                    document.getElementById('alice-encrypted').classList.remove('hidden');
                    
                    // Auto-fill Bob's field
                    document.getElementById('bob-encrypted-input').value = encryptedStr;
                    
                    debugLog('Message encrypted successfully');
                } else {
                    throw new Error(data.error || 'Unknown error');
                }
                
            } catch (error) {
                debugLog(`Encryption error: ${error.message}`);
                alert(`Encryption error: ${error.message}`);
            }
        }

        async function decryptMessage() {
            debugLog('Starting decryption...');
            
            const encryptedStr = document.getElementById('bob-encrypted-input').value.trim();
            if (!encryptedStr) {
                alert('Please paste the encrypted message!');
                return;
            }
            
            try {
                const encryptedData = JSON.parse(encryptedStr);
                
                const response = await fetch('/api/decrypt/bob', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ encrypted_data: encryptedData })
                });
                
                debugLog(`Decryption response status: ${response.status}`);
                
                if (!response.ok) {
                    throw new Error(`HTTP ${response.status}: ${response.statusText}`);
                }
                
                const data = await response.json();
                debugLog('Decryption response data:', data);
                
                if (data.success) {
                    document.getElementById('decrypted-output').innerHTML = 
                        `<strong>Decrypted Message:</strong><br>"${data.data.message}"<br><small>Algorithm: ${data.data.algorithm}</small>`;
                    document.getElementById('bob-decrypted').classList.remove('hidden');
                    
                    debugLog('Message decrypted successfully');
                } else {
                    throw new Error(data.error || 'Unknown error');
                }
                
            } catch (error) {
                debugLog(`Decryption error: ${error.message}`);
                alert(`Decryption error: ${error.message}`);
            }
        }

        // Initialize
        debugLog('Post-Quantum Messaging System loaded!');
        console.log('🔐 Ready to test post-quantum cryptography!');
    </script>
</body>
</html>'''

@app.route('/api/keys/<user_id>', methods=['POST'])
def api_generate_keys(user_id):
    log(f"🔑 API: Generate keys for {user_id}")
    try:
        result = pq_system.generate_keypair(user_id)
        return jsonify({'success': True, 'data': result})
    except Exception as e:
        log(f"❌ API: Key generation failed: {e}")
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/exchange/<user_id>', methods=['POST'])
def api_key_exchange(user_id):
    log(f"🤝 API: Key exchange for {user_id}")
    try:
        data = request.get_json()
        if not data or 'alice_public_key' not in data:
            return jsonify({'success': False, 'error': 'Missing alice_public_key'}), 400
        
        result = pq_system.perform_exchange(user_id, data['alice_public_key'])
        return jsonify({'success': True, 'data': result})
    except Exception as e:
        log(f"❌ API: Key exchange failed: {e}")
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/encrypt/<user_id>', methods=['POST'])
def api_encrypt(user_id):
    log(f"🔒 API: Encrypt for {user_id}")
    try:
        data = request.get_json()
        if not data or 'message' not in data:
            return jsonify({'success': False, 'error': 'Missing message'}), 400
        
        result = pq_system.encrypt_message(user_id, data['message'])
        return jsonify({'success': True, 'data': result})
    except Exception as e:
        log(f"❌ API: Encryption failed: {e}")
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/decrypt/<user_id>', methods=['POST'])
def api_decrypt(user_id):
    log(f"🔓 API: Decrypt for {user_id}")
    try:
        data = request.get_json()
        if not data or 'encrypted_data' not in data:
            return jsonify({'success': False, 'error': 'Missing encrypted_data'}), 400
        
        result = pq_system.decrypt_message(user_id, data['encrypted_data'])
        return jsonify({'success': True, 'data': result})
    except Exception as e:
        log(f"❌ API: Decryption failed: {e}")
        return jsonify({'success': False, 'error': str(e)}), 500

# Status endpoint for debugging
@app.route('/api/status')
def api_status():
    return jsonify({
        'oqs_working': pq_system.working,
        'sessions': list(SESSIONS.keys()),
        'timestamp': datetime.now().isoformat()
    })

if __name__ == '__main__':
    log("🚀 Starting Post-Quantum Secure Messaging Server")
    log(f"🔒 OQS Status: {'Working' if pq_system.working else 'Failed'}")
    log("🌐 Server: http://localhost:5000")
    log("=" * 60)
    
    app.run(debug=True, host='0.0.0.0', port=5000)