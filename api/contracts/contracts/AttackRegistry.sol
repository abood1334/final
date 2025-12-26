// contracts/contracts/AttackRegistry.sol
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.28;

contract AttackRegistry {
    struct AttackRecord {
        uint256 timestamp;
        string attackType;
        uint256 confidence;
        string sourceIp;
        string targetIp;
        address validator;
        bool verified;
    }
    
    mapping(bytes32 => AttackRecord) public attacks;
    bytes32[] public attackIds;
    
    event AttackRecorded(
        bytes32 indexed attackId,
        string attackType,
        uint256 timestamp,
        uint256 confidence
    );
    
    event AttackVerified(
        bytes32 indexed attackId,
        address validator
    );
    
    function recordAttack(
        uint256 _timestamp,
        string memory _attackType,
        uint256 _confidence,
        string memory _sourceIp,
        string memory _targetIp
    ) external returns (bytes32) {
        bytes32 attackId = keccak256(
            abi.encodePacked(
                _timestamp,
                _attackType,
                _sourceIp,
                _targetIp,
                block.timestamp,
                msg.sender
            )
        );
        
        attacks[attackId] = AttackRecord({
            timestamp: _timestamp,
            attackType: _attackType,
            confidence: _confidence,
            sourceIp: _sourceIp,
            targetIp: _targetIp,
            validator: address(0),
            verified: false
        });
        
        attackIds.push(attackId);
        
        emit AttackRecorded(attackId, _attackType, _timestamp, _confidence);
        
        return attackId;
    }
    
    function verifyAttack(bytes32 _attackId) external {
        require(attacks[_attackId].timestamp > 0, "Attack not found");
        require(!attacks[_attackId].verified, "Attack already verified");
        
        attacks[_attackId].validator = msg.sender;
        attacks[_attackId].verified = true;
        
        emit AttackVerified(_attackId, msg.sender);
    }
    
    function getAttackCount() external view returns (uint256) {
        return attackIds.length;
    }
    
    function getAttackIds(uint256 _offset, uint256 _limit) 
        external 
        view 
        returns (bytes32[] memory) 
    {
        require(_offset < attackIds.length, "Offset out of bounds");
        
        uint256 end = _offset + _limit;
        if (end > attackIds.length) {
            end = attackIds.length;
        }
        
        bytes32[] memory result = new bytes32[](end - _offset);
        for (uint256 i = _offset; i < end; i++) {
            result[i - _offset] = attackIds[i];
        }
        
        return result;
    }
}