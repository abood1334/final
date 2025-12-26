import { ethers } from "hardhat";

async function main() {
  const [deployer] = await ethers.getSigners();
  
  console.log("🚀 Deploying AttackRegistry contract...");
  console.log("📝 Deployer address:", deployer.address);
  console.log("💰 Account balance:", ethers.utils.formatEther(await deployer.getBalance()), "ETH");

  // Deploy AttackRegistry contract
  const AttackRegistry = await ethers.getContractFactory("AttackRegistry");
  console.log("⏳ Deploying contract...");
  
  const attackRegistry = await AttackRegistry.deploy();
  await attackRegistry.deployed();

  console.log("✅ AttackRegistry deployed to:", attackRegistry.address);
  console.log("🔗 Transaction hash:", attackRegistry.deployTransaction.hash);
  
  // Verify deployment by calling a view function
  console.log("🔍 Verifying deployment...");
  const attackCount = await attackRegistry.getAttackCount();
  console.log("📊 Initial attack count:", attackCount.toString());
  
  // Get network info
  const network = await ethers.provider.getNetwork();
  
  console.log("\n📋 Deployment Summary:");
  console.log("=".repeat(50));
  console.log("Contract Name: AttackRegistry");
  console.log("Contract Address:", attackRegistry.address);
  console.log("Network Name:", network.name);
  console.log("Chain ID:", network.chainId);
  console.log("Deployer:", deployer.address);
  console.log("Gas Used:", attackRegistry.deployTransaction.gasLimit?.toString());
  console.log("=".repeat(50));
  
  // Save deployment info to file
  const deploymentInfo = {
    contractName: "AttackRegistry",
    contractAddress: attackRegistry.address,
    network: network.name,
    chainId: network.chainId,
    deployer: deployer.address,
    transactionHash: attackRegistry.deployTransaction.hash,
    timestamp: new Date().toISOString()
  };
  
  console.log("\n💾 Deployment completed successfully!");
  return deploymentInfo;
}

// Execute deployment
main()
  .then(() => process.exit(0))
  .catch((error) => {
    console.error("❌ Deployment failed:", error);
    process.exit(1);
  });
