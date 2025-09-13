from flask import Blueprint, jsonify, request
from src.blockchain_api import blockchain

blockchain_bp = Blueprint('blockchain', __name__)

@blockchain_bp.route('/blockchain', methods=['GET'])
def get_blockchain():
    """Get the entire blockchain"""
    try:
        return jsonify({
            'success': True,
            'blockchain': blockchain.get_chain(),
            'length': len(blockchain.get_chain())
        }), 200
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@blockchain_bp.route('/add', methods=['POST'])
def add_block():
    """Add a new block to the blockchain"""
    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['citizen_id', 'data', 'action', 'authorized_by']
        for field in required_fields:
            if field not in data:
                return jsonify({
                    'success': False,
                    'error': f'Missing required field: {field}'
                }), 400
        
        # Validate data structure
        if 'type' not in data['data'] or 'fields' not in data['data']:
            return jsonify({
                'success': False,
                'error': 'Data must contain "type" and "fields"'
            }), 400
        
        # Add the block
        new_block = blockchain.add_block(
            citizen_id=data['citizen_id'],
            data=data['data'],
            action=data['action'],
            authorized_by=data['authorized_by']
        )
        
        return jsonify({
            'success': True,
            'message': 'Block added successfully',
            'block': new_block
        }), 201
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@blockchain_bp.route('/validate', methods=['GET'])
def validate_blockchain():
    """Validate the integrity of the blockchain"""
    try:
        is_valid = blockchain.is_valid_chain()
        return jsonify({
            'success': True,
            'is_valid': is_valid,
            'message': 'Blockchain is valid' if is_valid else 'Blockchain is invalid'
        }), 200
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@blockchain_bp.route('/citizen/<citizen_id>', methods=['GET'])
def get_citizen_blocks(citizen_id):
    """Get all blocks for a specific citizen"""
    try:
        citizen_blocks = [block for block in blockchain.get_chain() if block['citizen_id'] == citizen_id]
        return jsonify({
            'success': True,
            'citizen_id': citizen_id,
            'blocks': citizen_blocks,
            'count': len(citizen_blocks)
        }), 200
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@blockchain_bp.route('/block/<int:index>', methods=['GET'])
def get_block(index):
    """Get a specific block by index"""
    try:
        if index < 0 or index >= len(blockchain.get_chain()):
            return jsonify({
                'success': False,
                'error': 'Block index out of range'
            }), 404
        
        block = blockchain.get_chain()[index]
        return jsonify({
            'success': True,
            'block': block
        }), 200
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

